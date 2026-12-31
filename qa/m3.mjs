import { report, allowed } from './report.mjs'
import { chromium } from 'playwright-core'
import { mkdirSync, writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
process.chdir(fileURLToPath(new URL('.', import.meta.url)))
process.loadEnvFile('.env')
const web = 'https://dev.tutoref.tw', api = 'https://dev-api.tutoref.tw'
const summerId = process.env.QA_SUMMER_ID
const roles = {tpleader:'/admin/review',familyleader:'/review/family',writer:'/review/tasks',reviewer:'/review/tasks'}
const accounts = new Map()
for (const role of Object.keys(roles)) {
  const email = process.env[role+'_EMAIL']
  if (!email || !process.env[role+'_PASSWORD'] || accounts.has(email))
    throw Error('請檢查 qa/.env 的四組獨立測試帳號與密碼')
  accounts.set(email,role)
}
if (process.argv.includes('--initialize-summer') && !summerId)
  throw Error('初始化前須在 qa/.env 設定 QA_SUMMER_ID')
const run = 'runs/' + new Date().toISOString().replaceAll(':','-')
mkdirSync(run, {recursive:true,mode:0o700})
console.log(run)
const browser = await chromium.launch({channel:'chrome',headless:true})
const results = []
for (const [user,path] of Object.entries(roles)) {
  const ctx = await browser.newContext({serviceWorkers:'block'})
  const page = await ctx.newPage()
  page.setDefaultTimeout(10000)
  const row = {user,path,errors:[]}
  results.push(row)
  await ctx.route('**/*', route => {
    const req = route.request(), url = new URL(req.url())
    if (![web,api].includes(url.origin)) return route.abort()
    if (['GET','HEAD','OPTIONS'].includes(req.method())) return route.continue()
    if (req.method()==='POST' && url.href===api+'/api/v2/auth/login/') return route.continue()
    return route.abort()
  })
  page.on('response',r=>{
    const u=new URL(r.url())
    if (r.status()>=400 && u.origin===api) row.errors.push([u.pathname,r.status()])
  })
  try {
    await page.goto(web+'/login',{waitUntil:'domcontentloaded'})
    await page.getByPlaceholder('輸入電子信箱').fill(process.env[user+'_EMAIL'])
    await page.getByPlaceholder('輸入密碼').fill(process.env[user+'_PASSWORD'])
    const [login] = await Promise.all([
      page.waitForResponse(r=>r.url()===api+'/api/v2/auth/login/' && r.request().method()==='POST'),
      page.locator('button[type=submit]').click()
    ])
    row.login=login.status()
    if(!login.ok()) continue
    const res=await ctx.request.get(api+'/api/v2/review/me/context',{maxRedirects:0})
    row.context=res.status()
    if(!res.ok()) continue
    let data=await res.json()
    if (user==='tpleader') {
      const list=await ctx.request.get(api+'/api/v2/organization/terms',{maxRedirects:0})
      row.listStatus=list.status()
      if(list.ok()) row.testTerms=(await list.json()).filter(t=>['27 夏','28 冬','28 夏'].includes(t.label))
    }
    row.term=data.current_term
    if(user==='tpleader' && row.term?.id) {
      const query='?term_id='+encodeURIComponent(row.term.id)
      row.inventory={}
      for (const [name,path] of Object.entries({
        roster:'organization/roster'+query,members:'organization/members'+query,
        schedules:'review/schedules'+query,rubrics:'review/rubrics'+query,
        plans:'review/family-plans?all_families=true&stage=initial'
      })) {
        const reply=await ctx.request.get(api+'/api/v2/'+path,{maxRedirects:0})
        const entry=row.inventory[name]={http:reply.status()}
        if(!reply.ok()) continue
        const items=await reply.json()
        if(!Array.isArray(items)) continue
        entry.count=items.length
        if(name==='roster'||name==='members') entry.testUsers=items.filter(m=>
          accounts.has(m.email)
        ).map(m=>[accounts.get(m.email),m.status,m.roles?.map(r=>r.role)])
      }
    }
    if(process.argv.includes('--initialize-summer') && user==='tpleader' &&
       allowed(row.term) && row.term.id===summerId && row.inventory.schedules.count===0) {
      const fresh=await ctx.request.get(api+'/api/v2/review/me/context',{maxRedirects:0})
      const now=await fresh.json()
      if(!allowed(now.current_term) || now.current_term.id!==summerId ||
          !now.capabilities.includes('schedule.manage')) throw Error('term or role changed')
      await ctx.request.get(api+'/api/v2/auth/csrf/',{maxRedirects:0})
      const csrf=(await ctx.cookies(api+'/api/v2/review/schedules')).find(c=>/csrf/i.test(c.name))
      if(!csrf) throw Error('csrf')
      const due=weeks=>{
        const date=new Date(Date.now()+weeks*7*86400000)
        date.setUTCHours(15,59,0,0)
        return date.toISOString()
      }
      const items=['initial','final'].map((stage,i)=>({stage,round_no:1,
        submission_due_at:due(2*i+1),review_due_at:due(2*i+2)}))
      row.setup={items}
      const saved=await ctx.request.put(api+'/api/v2/review/schedules',{
        maxRedirects:0,headers:{Origin:web,Referer:web+'/', 'X-CSRFToken':csrf.value},
        data:{term_id:summerId,items}
      })
      row.setup.http=saved.status()
      if(saved.ok()) {
        data=await (await ctx.request.get(api+'/api/v2/review/me/context',{maxRedirects:0})).json()
        row.setup.verified=data.current_term?.id===summerId && items.every(item=>
          ['submission_due_at','review_due_at'].every(k=>Date.parse(item[k])===Date.parse(data.stage_state[item.stage][k])))
      } else {const problem=await saved.json().catch(()=>({}));row.setup.reason=problem.error_code??problem.detail?.map?.(d=>d.loc)}
    }
    row.roles=data.roles.map(r=>r.role)
    row.capabilities=data.capabilities
    row.stage=data.stage_state
    await page.goto(web+path,{waitUntil:'domcontentloaded'})
    await page.waitForLoadState('networkidle',{timeout:12000}).catch(()=>{})
    row.version=(await page.locator('body').innerText()).match(/\b\d{4}\.\d+\.\d+\b/)?.[0]
    row.route=new URL(page.url()).pathname
    row.headings=await page.locator('h1,h2,[role=tab]').allTextContents()
    await page.screenshot({path:run+'/'+user+'.png',fullPage:true})
  } catch(e) {row.error=['csrf','term or role changed'].includes(e.message)?e.message:e.name}
  finally {
    await ctx.close()
    console.log(JSON.stringify(row))
    writeFileSync(run+'/observations.json', JSON.stringify(results,null,2),{mode:0o600})
  }
}
await browser.close()
process.exitCode=report(run,results)
