import { chromium } from 'playwright-core'
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs'
import assert from 'node:assert/strict'
import { fileURLToPath } from 'node:url'
import {execFileSync} from 'node:child_process'

process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const f=JSON.parse(readFileSync(process.env.QA_WORK+'/fixture.json'))
const web='http://127.0.0.1:23000', api='http://127.0.0.1:28000', mail='http://127.0.0.1:28025/api/v1/'
const out='../runs/local-'+new Date().toISOString().replaceAll(':','-')
mkdirSync(out,{recursive:true,mode:0o700})
console.log(out)
const revision=repo=>execFileSync('git',['-C',process.env.QA_SRC+'/'+repo,'rev-parse','--short','HEAD']).toString().trim()
const log=['# 本機 M2 與 M3 流程驗收','', '前端 '+revision('tutoref')+'，後端 '+revision('tutoref_backend')+'。隔離的 27 夏、合成教案與模擬檔案連結。瀏覽器登入與畫面取證，家長送件及驗收者暫存、提交用 UI，其餘業務操作走 HTTP API，寄送使用 Mailpit。','']
function note(msg){ console.log(msg); log.push('- '+msg); writeFileSync(out+'/report.md',log.join('\n')+'\n') }
const mailget=async path=>(await fetch(mail+path,{redirect:'error'})).json()
const messages=async()=> (await mailget('messages')).messages
const inbox=await messages()
assert.ok(inbox.some(m=>m.Subject==='QA SMTP check' && m.To[0].Address==='probe@example.test'))
note('Pass · Mailpit 收到 SMTP 探測信')
const browser=await chromium.launch({channel:'chrome'})
const users={}
async function login(role) {
  const ctx=await browser.newContext({serviceWorkers:'block'})
  await ctx.route('**/*',r=>[web,api].includes(new URL(r.request().url()).origin)?r.continue():r.abort())
  const page=await ctx.newPage()
  await page.goto(web+'/login')
  await page.getByPlaceholder('輸入電子信箱').fill(role+'@example.test')
  await page.getByPlaceholder('輸入密碼').fill(f.password)
  const [r]=await Promise.all([page.waitForResponse(r=>r.url().endsWith('/auth/login/')&&r.request().method()==='POST'),page.locator('button[type=submit]').click()])
  assert.equal(r.status(),200)
  users[role]={ctx,page}
  const me=await call(role,'review/me/context')
  assert.equal(me.current_term.id,f.term)
  note('Pass · '+role+' 前端登入，期別一致')
}
async function call(role,path,data,method=data?'POST':'GET',key=crypto.randomUUID(),check=true) {
  const {ctx}=users[role]
  const csrf=(await ctx.cookies(api)).find(c=>c.name==='csrftoken')
  const r=await ctx.request.fetch(api+'/api/v2/'+path,{method,data,maxRedirects:0,
    headers:{Origin:web,Referer:web+'/', 'X-CSRFToken':csrf?.value??'', 'Idempotency-Key':key}})
  const body=await r.json().catch(()=>null)
  if(!r.ok()&&check) throw Error(role+' '+path+' HTTP '+r.status()+' '+JSON.stringify(body?.errors??body?.detail??body?.message??'').slice(0,220))
  return check?body:{status:r.status(),body}
}
async function screen(role,path,label,match) {
  const {page}=users[role]
  await page.goto(web+path)
  await page.getByText(match).first().waitFor({timeout:15000}).catch(()=>{})
  const visible=await page.getByText(match).first().isVisible()
  await page.screenshot({path:out+'/'+label+'.png',fullPage:true})
  note((visible?'Pass':'待查')+' · ['+role+' '+path+']('+label+'.png) 檢查 '+match)
  if(!visible) process.exitCode=1
}
const admin=(...args)=>call('leader',...args)
const term_id=f.term, stage='initial'
const jobs='review/jobs?term_id='+term_id+'&stage=initial'
const names=['parent','writer','reviewer']
try {
  await login('leader')
  const due=n=>new Date(Math.floor(Date.now()/60000)*60000+n*86400000).toISOString()
  await admin('review/schedules',{term_id,items:['initial','final'].map((stage,i)=>({stage,round_no:1,submission_due_at:due(i*2+1),review_due_at:due(i*2+2)}))},'PUT')
  const members=names.map(role=>({name:role,email:role+'@example.test',assignments:[{role,family_id:role==='reviewer'?f.other:f.family}]}))
  await admin('organization/roster',{term_id,members})
  const invites=await messages()
  for(const role of names) {
    const email=role+'@example.test'
    const msg=invites.find(m=>m.To[0].Address===email)
    assert.ok(msg,'缺少邀請 '+role)
    const link=(await mailget('message/'+msg.ID)).Text.match(/http:\/\/127\.0\.0\.1:23000\/claim-invitation\?token=([^\s]+)/)
    assert.ok(link,'邀請連結')
    await login(role)
    await call(role,'organization/claim-invitation',{token:link[1],account_email:email})
    assert.ok((await call(role,'review/me/context')).roles.some(r=>r.role===role))
    note('Pass · '+role+' 邀請信、認領、角色讀回')
  }
  await screen('parent','/review/family','family','QA 紙飛機')
  const submit={term_id,stage,family_id:f.family,plan_ids:[f.plan]}
  const button=(page,name)=>page.getByRole('button',{name,exact:true})
  const parent=users.parent.page
  const open=parent.getByRole('button',{name:/^送出.*初驗/})
  await open.click()
  await button(parent,'返回修改').click()
  assert.equal((await admin(jobs)).length,0)
  await open.click()
  const [sent]=await Promise.all([
    parent.waitForResponse(r=>r.request().method()==='POST' && r.url().endsWith('/review/family-submissions')),
    button(parent,'確認並送出').click()
  ])
  assert.equal(sent.status(),200)
  const first=await sent.json()
  const id=await sent.request().headerValue('idempotency-key')
  assert.ok(id)
  note('Pass · 家長取消未建立任務，重新確認送件成功')
  const again=await call('parent','review/family-submissions',submit,'POST',id)
  assert.ok(first.id && first.snapshot_count===1 && first.id===again.id)
  note('Pass · 家長送件與同鍵重送取得同一筆快照送件')
  const [job]=await admin(jobs)
  assert.equal(job.plan_id,f.plan)
  const path='review/jobs/'+job.id
  await admin('review/assignments/bulk',{term_id,items:[{job_id:job.id,slot_label:'A',reviewer_id:f.reviewer}]},'PUT')
  assert.equal((await call('reviewer',jobs+'&assigned_to=me')).length,0)
  await admin('review/assignments/publish',{term_id,stage,send_email:true,title:'QA assignment',body:'QA task'})
  assert.equal((await call('reviewer',jobs+'&assigned_to=me'))[0].id,job.id)
  note('Pass · 任務發布前不可見，發布後可見')
  await screen('reviewer','/review/tasks','tasks','QA 紙飛機')
  const reviewer=users.reviewer.page
  await reviewer.getByRole('link',{name:'開始驗收'}).click()
  const comment=reviewer.getByLabel(/整體評語/)
  await comment.fill('QA 初驗回饋')
  await reviewer.getByLabel(/內部備註/).fill('internal-only')
  assert.ok(!(await call('reviewer',path+'/workspace')).my_submission)
  await button(reviewer,'暫存').click()
  await reviewer.getByText(/已暫存，任務狀態/).first().waitFor()
  await reviewer.reload()
  assert.equal(await comment.inputValue(),'QA 初驗回饋')
  await reviewer.screenshot({path:out+'/draft.png'})
  note('Pass · [手動暫存前未寫入，重載後保留評語](draft.png)')
  await button(reviewer,'完成初驗').click()
  await button(reviewer,'返回檢查').click()
  assert.equal((await call('reviewer',path+'/workspace')).my_submission.review_state,'draft')
  await button(reviewer,'完成初驗').click()
  const [done]=await Promise.all([
    reviewer.waitForResponse(r=>r.request().method()==='POST' && r.url().endsWith('/initial-submission')),
    button(reviewer,'確認完成').click()
  ])
  assert.equal(done.status(),200)
  note('Pass · 驗收者手動暫存及正式提交')
  const decision=path+'/decision'
  await admin(decision,{decision:'remedial',reason:'QA 補驗'},'PUT')
  await admin(decision+'/confirm',{})
  await admin(decision+'/lock',{})
  const author=async()=> (await call('writer',jobs+'&author=me')).find(j=>j.id===job.id)
  assert.equal((await author()).decision,null)
  note('Pass · 組長判定、確認、鎖定，作者未見未公告結果')
  await screen('leader','/admin/review','leader','本期驗收管理')
  const pub={term_id,stage,job_ids:[job.id],title:'QA result',body:'QA result body',send_email:true}
  const pubKey=crypto.randomUUID()
  const published=await admin('review/results/publish',pub,'POST',pubKey)
  assert.equal((await author()).decision,'remedial')
  note('Pass · 作者公告後可見補驗')
  await screen('writer','/review/tasks','writer','QA 紙飛機')
  const repeat=await admin('review/results/publish',pub,'POST',pubKey,false)
  const same=repeat.body?.announcement_id===published.announcement_id && !!published.announcement_id
  const before=(await messages()).filter(m=>m.Subject.endsWith('QA result')).flatMap(m=>m.To.map(t=>t.Address))
  note('首次發布後、重試前 Mailpit 結果信收件人為 '+before.map(a=>a.split('@')[0]).sort().join('、')+'。writer 首次模擬失敗')
  assert.ok(!before.includes('writer@example.test') && before.includes('parent@example.test'))
  execFileSync(process.env.QA_PY,['manage.py','shell'],{
    cwd:process.env.QA_WORK+'/api',input:readFileSync('verify.py'),encoding:'utf8'
  })
  const delivery='review/announcements/'+published.announcement_id
  const status=await admin(delivery+'/delivery')
  assert.equal(status.failed.length,1)
  assert.ok(status.failed[0].reason)
  await admin(delivery+'/retry',{})
  const retried=await admin(delivery+'/delivery')
  assert.equal(retried.failed.length,0)
  assert.equal(retried.history[0].retry,true)
  assert.equal(retried.history[0].sent,1)
  note('Pass · F07-R9 重送未重複寫入，資料庫僅一份公告、發布紀錄和回饋。重送 HTTP '+repeat.status+(same?'，回傳原公告 ID':'，未回傳原公告 ID'))
  if (!same && repeat.status!==400) process.exitCode=1
  note('Pass · F08-R1 模擬 writer 失敗且 parent 成功，組長用重試 API 僅補寄一封，有重試紀錄。未驗證管理者重試按鈕')
  const all=await messages()
  for (const [subject,expected] of [['QA assignment',['reviewer']],['QA result',['parent','writer']]]) {
    const actual=all.filter(m=>m.Subject.endsWith(subject)).flatMap(m=>m.To.map(t=>t.Address.split('@')[0])).sort()
    const ok=JSON.stringify(actual)===JSON.stringify(expected)
    note((ok?'Pass':'Fail')+' · '+subject+' 預期 '+expected+'，收到 '+actual)
    if(!ok) {
      note('請開發確認 F07-R18、F08-R2。unrelated 為同家其他撰寫者，未參與本次送件。')
      process.exitCode=1
    }
  }
  await login('unrelated')
  const seen=await call('unrelated','review/announcements/'+published.announcement_id,undefined,'GET',undefined,false)
  note(([403,404].includes(seen.status)?'Pass':'Fail')+' · F07-R18 同家無關作者讀取結果公告 HTTP '+seen.status+'，預期不可見')
  if(![403,404].includes(seen.status)) {
    process.exitCode=1
    note('高優先級 · 以同家其他作者 GET /api/v2/review/announcements/{本次公告 ID}，公告標題核對 '+(seen.body?.title===pub.title?'一致':'待查')+'。請檢查結果公告產生時的對象限制及站內與郵件共用的 recipient_ids。')
  }
  const round=await admin(path+'/remedial',{})
  assert.ok(round.source_job_id===job.id && round.round_no===2 && round.source_stage==='initial')
  note('Pass · 第 2 輪初驗連回原任務。後續重新送件與跨輪隔離尚未驗證')
} catch(e) {
  note('Blocked · '+e.message.split('\n')[0].slice(0,280))
  console.error(e.stack.split('\n').filter(l=>l.includes('flow.mjs')).join('\n'))
  process.exitCode=1
} finally {await browser.close()}
