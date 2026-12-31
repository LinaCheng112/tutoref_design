import { readFileSync, writeFileSync } from 'node:fs'

export function allowed(term, summerId = process.env.QA_SUMMER_ID) {
  if (!term?.id || term.is_active !== true || term.is_readonly !== false) return false
  if (String(term.academic_year) === '27') {
    return !!summerId && term.id === summerId && term.label === '27 夏' && term.semester_period === '夏'
  }
  return term.id !== summerId && String(term.academic_year) === '28' &&
    ['冬','夏'].includes(term.semester_period) && term.label === '28 '+term.semester_period
}

export function report(run, rows) {
  const term = rows[0]?.term
  const issues = []
  if (!allowed(term)) issues.push('目前未確認為可操作的 27 夏、28 冬或 28 夏')
  const caps = {tpleader:'review.manage',familyleader:'family.submit',writer:'plan.current_author',reviewer:'review.submit'}
  for (const [name,cap] of Object.entries(caps)) {
    const r = rows.find(item => item.user === name)
    if (!r?.term || r.error || r.route !== r.path || r.term.id !== term?.id)
      issues.push(name+' 登入、頁面或期別待查')
    if (!r?.capabilities?.includes(cap)) issues.push(name+' 缺少 '+cap)
    if (r?.errors?.length) issues.push(name+' 的 API 錯誤需查閱 observations.json')
  }
  if (!['initial','final'].every(s=>rows[0]?.stage?.[s]?.submission_due_at && rows[0]?.stage?.[s]?.review_due_at))
    issues.push('未取得完整四項時程')
  const blocked = !allowed(term)
  const cases = [...readFileSync('../docs/validation/test-cases.md','utf8').matchAll(/^### (TC-F07-\d+) — (.+)$/gm)]
  if (!cases.length) throw Error('找不到 M3 案例')
  const lines = [
    '# M3 dev 驗收紀錄', '',
    '執行批次 '+run+'。前端 https://dev.tutoref.tw ，API https://dev-api.tutoref.tw/api/v2 。',
    '頁尾版本 '+(rows[0]?.version || '未取得')+'，部署 commit 未取得。', '',
    '本輪以獨立 Chrome 工作階段登入，讀取 review/me/context，再開啟角色頁面。'+(rows[0]?.setup?
      '27 夏初始化時程 HTTP '+(rows[0].setup.http??'未知')+'，讀回比對'+(rows[0].setup.verified?'一致':'待查')+'。inventory 為初始化前數量。':'登入以外未執行業務寫入。'),'',
    '|帳號代稱|登入 / context HTTP|期別|角色|實際路徑|證據|','|---|---|---|---|---|---|',
    ...rows.map(r=>'|'+[r.user,(r.login??'—')+' / '+(r.context??'—'),r.term?.label??'未知',r.roles?.join('、')||'未取得角色',r.route??'—',r.error||(r.route?'['+r.user+']('+r.user+'.png)':'無截圖')].join('|')+'|'),
    '', '[API 摘要與期別 ID](observations.json)', '',
    '期別清單查詢結果為'+(rows[0]?.testTerms?.map(t=>t.label).join('、') || (rows[0]?.testTerms?'未列出 27 夏、28 冬或 28 夏':'未知'))+'。','',
    ...issues.map(i=>'- '+i), '',
    '## 驗收範圍', '',
    '各案角色、前置、操作與預期見[案例](../../../docs/validation/test-cases.md)，依 [F07](../../../docs/features/F07-revision-and-rereview.md) 與 F08 補充工程驗證。', '',
    '|案例|結果|觀察|','|---|---|---|',
    ...cases.map(([,id,title])=>'|'+id+' '+title+'|'+(blocked?'Blocked|本輪專用期別流程受阻，詳上方紀錄':'未測|待操作與取證')+'|'),
    '', 'M3-T2～T6 的交易、並行、發布、稽核、輪次與寄送仍未驗證。未判定產品通過。',''
  ]
  writeFileSync(run+'/report.md',lines.join('\n'),{mode:0o600,flag:'wx'})
  return issues.length ? 2 : 0
}
