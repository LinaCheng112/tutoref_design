"""Generate one offline team hub, its Mermaid map, and legacy entry redirects."""
from pathlib import Path
from html import escape as e
import json,hashlib,textwrap
ROOT=Path(__file__).resolve().parent
flow=json.loads((ROOT/'docs/collaboration/workflow.json').read_text())
registry=json.loads((ROOT/'prototype/current.json').read_text())
c,b=registry['current'],registry['baseline']
for item in [c,b]:
 p=(ROOT/'prototype'/item['path']).resolve()
 assert p.is_relative_to((ROOT/'prototype').resolve()) and p.is_file()
assert hashlib.sha256((ROOT/'prototype'/c['path']).read_bytes()).hexdigest()==c['sha256'],'Update prototype/current.json after changing the recommended artifact'
roles={r['id']:r for r in flow['roles']};steps=flow['steps'];assert [s['id'] for s in steps]==list(range(1,10))
for s in steps:assert s['owner'] in roles
cols={r['id']:i for i,r in enumerate(flow['roles'])};xs={k:190+330*v for k,v in cols.items()};ys={s['id']:95+(s['id']-1)*135 for s in steps}
svg=['<svg viewBox="0 0 1120 1370" role="img" aria-labelledby="map-title map-desc"><title id="map-title">三種角色的完整交接流程</title><desc id="map-desc">由 UIUX 組員整理需求、組員定方向、組員設計與走查、組長接受，再交開發與測試，確認 UX 結果並回收下一輪需求。每個節點可開詳細操作。虛線表示退回。</desc><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="#66736f"/></marker></defs>']
for role,i in cols.items():
 x=35+330*i
 svg.append(f'<rect x="{x}" y="10" width="310" height="1320" rx="12" fill="#f4f6f5"/><text x="{x+155}" y="47" text-anchor="middle" class="lane-title">{e(roles[role]["name"])}</text>')
for s,n in zip(steps,steps[1:]):
 svg.append(f'<path class="edge" d="M{xs[s["owner"]]} {ys[s["id"]]+90} L{xs[n["owner"]]} {ys[n["id"]]}" marker-end="url(#arrow)"/>')
svg.append(f'<path class="return-edge" d="M{xs[steps[1]["owner"]]-130} 275 H20 V140 H60" marker-end="url(#arrow)"/><text x="22" y="245" class="return-label">補資料</text>')
# Main loop uses the outer edge; detailed return routes are listed below the map.
svg.append(f'<path class="return-edge" d="M980 {ys[9]+45} H1090 V70 H{xs["ux"]} V95" marker-end="url(#arrow)"/><text x="1070" y="580" class="return-label" transform="rotate(90 1070 580)">下一輪回饋 → 1</text>')
for s in steps:
 x=xs[s['owner']]-130;y=ys[s['id']]
 short=s['output'].split('；')[0]
 lines=textwrap.wrap(short,16)[:2]
 svg.append(f'<a href="#step-{s["id"]}" data-owner="{s["owner"]}" aria-label="第 {s["id"]} 步 {e(s["title"])}"><rect x="{x}" y="{y}" width="260" height="90" rx="10" class="node"/><text x="{x+14}" y="{y+25}" class="node-title">{s["id"]}. {e(s["title"])}</text>')
 for i,line in enumerate(lines):svg.append(f'<text x="{x+14}" y="{y+49+i*19}" class="node-output">交出：{e(line) if i==0 else e(line)}</text>' if i==0 else f'<text x="{x+14}" y="{y+68}" class="node-output">{e(line)}</text>')
 svg.append('</a>')
svg.append('</svg>')
mermaid=['flowchart TB']
for role in flow['roles']:
 mermaid.append(f'  subgraph {role["id"]}["{role["name"]}"]')
 for s in steps:
  if s['owner']==role['id']:mermaid.append(f'    S{s["id"]}["{s["id"]}. {s["title"]}<br/>交出：{s["output"]}"]')
 mermaid.append('  end')
for s,n in zip(steps,steps[1:]):mermaid.append(f'  S{s["id"]} --> S{n["id"]}')
for r in flow['returns']:mermaid.append(f'  S{r["from"]} -. "{r["label"]}" .-> S{r["to"]}')
md='# 團隊角色與完整交接流程\n\n由 workflow.json 生成；人類只需開根目錄 [團隊工作台](../../index.html)。三種人員角色不等同產品內的教案組長／管理帳號；AI 是輔助工具，不接手人的產品決策或發布權責。\n\n```mermaid\n'+'\n'.join(mermaid)+'\n```\n\n'
md+='| 步驟／主責 | 使用什麼 | 收到什麼 | 交出什麼／交給誰 |\n|---|---|---|---|\n'
for s in steps:md+=f'| {s["id"]}. {s["title"]}／{roles[s["owner"]]["name"]} | {s["skill"]} | {s["input"]} | {s["output"]} → {s["receiver"]} |\n'
md+='\n這九個節點是交接導航，不是九場會議。小題可在同一對話連做；相同角色的人可兼任，責任與決策來源仍分清楚。第 2 步由組員自行決定；組長在第 5／8 步接受設計與確認 UX，開發可提早諮詢。每輪保留 spec／working／一份交付包，不另建九份文件。\n'
(ROOT/'docs/collaboration/team-workflow.md').write_text(md)
html='''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tutoref 團隊工作台</title><style>
*{box-sizing:border-box}body{margin:0;color:#24332e;background:#f5f6f3;font:16px/1.8 system-ui,sans-serif}header,main,footer{max-width:1160px;margin:auto;padding:24px}h1,h2,h3{line-height:1.4}h1{margin-bottom:8px}a{color:#225e49}nav,.actions,.role-picks{display:flex;gap:12px;flex-wrap:wrap}.card,details{background:white;border:1px solid #d8ded9;border-radius:12px;padding:20px;margin:18px 0}.cta{display:inline-block;padding:12px 18px;background:#243b30;color:white;border-radius:8px;text-decoration:none}button,select{font:inherit;padding:8px 12px;cursor:pointer}summary{cursor:pointer;font-weight:700}.prompt pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:14px;background:#f4f5f1;font:14px/1.8 ui-monospace,monospace}.scroll{overflow:auto}table{border-collapse:collapse;width:100%}td,th{padding:10px;text-align:left;vertical-align:top;border-bottom:1px solid #dde2dc}svg{display:block;width:100%;height:auto;min-width:760px}.lane-title{font-size:18px;font-weight:700;fill:#24332e}.edge{fill:none;stroke:#66736f;stroke-width:2}.return-edge{fill:none;stroke:#917044;stroke-width:1.7;stroke-dasharray:5 4}.return-label{font-size:12px;fill:#735c37}.node{fill:white;stroke:#93a59b;stroke-width:1.5}.node-title{font-size:15px;font-weight:700;fill:#24332e}.node-output{font-size:12px;fill:#465c50}a[data-owner].selected .node{fill:#edf5ee;stroke:#21583d;stroke-width:3}details.selected{border:2px solid #21583d}.badge{font-size:13px;background:#edf2ec;padding:4px 8px;border-radius:5px}.muted{color:#536259}iframe{width:100%;height:75vh;border:1px solid #ddd;border-radius:8px}.flow-nodes{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0}.flow-nodes a{display:inline-block;padding:7px 10px;border:1px solid #cbd4ce;border-radius:6px;background:white}[aria-current]{outline:2px solid #21583d}:focus-visible{outline:3px solid #b46f25;outline-offset:3px}.role-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.role-grid .card{margin:8px 0}.return-list{display:flex;flex-wrap:wrap;gap:8px}.return-list a{padding:5px 9px;background:#f6f1e8;border-radius:6px;font-size:14px}@media(max-width:700px){header,main,footer{padding:16px}.role-grid{grid-template-columns:1fr}}
</style></head><body><header><h1>Tutoref 團隊工作台</h1><p>只記住這一頁：找目前原型、看自己這一步、查小百科，再把東西交給下一位。</p><nav><a href="#workflow">完整流程圖</a><a href="#steps">我現在怎麼做</a><a href="#handoff">交付範例與 test cases</a><a href="#wiki">UIUX 小百科</a><a href="#prototype-versions">版本與升版</a></nav></header><main>'''
html+=f'''<section class="card" id="current-prototype"><span class="badge">目前推薦原型 · {e(c['status'])}</span><h2>{e(c['title'])}</h2><div class="actions"><a class="cta" id="open-current" href="prototype/{e(c['path'])}" target="_blank" rel="noopener">開啟目前原型 ↗</a><a href="#workflow">先看我在哪一步 ↓</a></div><p class="muted">內容版本：{e(c['contentCommit'] or '未提交')} · {e(c.get('workflowNote', '接受狀態以紀錄為準；工程完成狀態另行核對。'))}</p><details><summary>範圍與試用限制</summary><p>{e(c['scope'])}</p><p>本機假資料，重整還原；文件更新不一定改變原型版本。</p></details></section>'''
html+='<section id="workflow"><h2>完整流程：誰收到什麼，再交給誰</h2><p>三欄是三種人的責任。實線是交接順序，虛線是退回／下一輪。點節點即可看操作與可複製提示。這不是九場會議，同一個小題可連續完成。</p><div class="role-picks"><label for="role-filter">先選你的角色：</label><select id="role-filter"><option value="all">看全部交接</option>'+''.join(f'<option value="{r["id"]}">{e(r["name"])}</option>' for r in flow['roles'])+'</select><span id="role-status" role="status">顯示全部角色</span></div><details><summary>三種角色各負責什麼？（需要時展開）</summary><div class="role-grid">'
for r in flow['roles']:html+=f'<article class="card"><h3>{e(r["name"])}</h3><p>{e(r["description"])}</p></article>'
html+='</div><p>這是團隊協作角色，不是產品內的「教案組長／管理帳號」。AI 協助整理與修改，人仍負責產品決策、實際測試及工程發布。</p></details><div class="scroll" id="workflow-diagram">'+''.join(svg)+'</div><div class="return-list">'
for r in flow['returns']:html+=f'<a href="#step-{r["to"]}">{r["from"]} → {r["to"]}：{e(r["label"])}</a>'
html+='</div><details><summary>只有來源互相矛盾，才插入 Spec Reconciler</summary><p>它在任何一步暫時整理互斥來源、影響和待決問題，釐清或記錄阻擋後回原階段；不是每個人都要另外跑一次。未知規則不能由 AI 或測試通過自行定案。</p></details></section><section id="steps"><h2>我現在怎麼做：展開自己的那一步</h2><p>用能讀此 repo 的 AI 對話開始；先問它看得到哪些檔案。點下方「複製提示」貼到該對話，同一題接著聊，不必每步新開聊天。只有純聊天時，先附當次 spec／SKILL.md，缺資料再補。開發／測試可直接看交付包和案例，不需要先學四個 skills。</p><ol class="flow-nodes">'
for s in steps:html+=f'<li><a href="#step-{s["id"]}">{s["id"]}. {e(s["title"])}</a></li>'
html+='</ol>'
for s in steps:
 html+=f'''<details id="step-{s['id']}" data-owner="{s['owner']}"><summary>{s['id']}. {e(s['title'])}　<span class="badge">{e(roles[s['owner']]['name'])}</span></summary><p><b>先拿到：</b>{e(s['input'])}</p><p><b>使用：</b>{e(s['skill'])}</p><p><b>這一步做：</b>{e(s['action'])}</p><p><b>交出：</b>{e(s['output'])}</p><p><b>下一位：</b>{e(s['receiver'])}</p><p><b>何時往下：</b>{e(s['gate'])}</p><div class="prompt"><button data-copy="prompt-{s['id']}" hidden>複製這一步提示</button><pre id="prompt-{s['id']}">{e(s['prompt'])}</pre></div><button class="wiki-jump" data-wiki="{s['wiki']}">查相關原則：{e(s['wiki'])}</button></details>'''
html+='''</section><section class="card" id="handoff"><h2>最後交付哪些東西？一個交付包連結就能接手</h2><p>不用每一步另寫一份報告。規則放 spec，設計中的畫面放 working，接受後交付 master；交付包只連到它們，補上本輪測試與限制。開發／測試收到包後能知道可做什麼、在哪個版本測、遇問題交回誰。</p><div class="actions"><a href="docs/examples/change-package-F07.md">看已接受的 F07 交付包</a><a href="docs/examples/change-package-F01.md">看 F01 交付範例</a><a href="docs/validation/F01-test-case-examples.md">看完整 test cases</a><a href="skills/README.md">四個 skills 使用時機</a><a href="docs/collaboration/skill-output-templates.md">每步產出模板與 review checklist</a></div><div class="scroll"><table><tr><th>角色／前置</th><th>步驟</th><th>預期</th><th>實際結果</th></tr><tr><td>本期組長；新期時程尚空</td><td>只填初驗送件截止，按儲存</td><td>提示缺項、不保存日期、保留已填輸入</td><td>本機等價腳本 Pass；dev／人工結果需另填環境、版本與證據</td></tr></table></div><p>工程回報請區分：程式缺陷→6、UX 問題→3、規則不明→2。修正後重跑相關案例，不能只在聊天說「好了」。</p></section>
<section id="f01-example"><h2>需要時展開：F01 這輪怎麼對應</h2><details><summary>F01 從需求、試用到工程接手的例子</summary><p>1–2：從「開始新的一期」檢查流程與一次回答問題，確認四個截止、跨期資料與 B 電腦時間。3–4：做 working，實際試用後補團本、刪冗文並回用樣式；本機 87 項檢查與 413 次頁面巡覽不等於工程完成。</p><p>2026-12-20 已完成第 5 步的 F01／團本／文案接受與 prototype master 升版，可供第 6 步工程接手；第 6–9 步的 dev 實作、雙人切期測試與正式部署尚未宣稱完成。接受紀錄只涵蓋明列範圍。</p><p>DQ-005 仍 Open，F02-B 產品驗收 Blocked。後續 F07 的 DEC-F07-02 已確認手動暫存／鎖定前更新；目前接受狀態與範圍請看頁首原型版本及接受紀錄，不回寫 F01 當時的測試結果。</p></details></section>
<section class="card" id="wiki"><h2>UIUX 小百科：就在這裡查</h2><p>不用記住另一個檔案。展開後可搜尋、看正反 UI 示意；上方步驟的「查相關原則」會直接打開這裡。AI 仍只讀相關 Markdown，不每次載入完整百科。</p><details id="wiki-panel"><summary>展開小百科與搜尋</summary><iframe id="wiki-frame" title="UIUX 入門小百科：搜尋與介面示例" data-src="docs/ui/uiux-wiki.html" loading="lazy"></iframe><p><a href="docs/ui/uiux-wiki.html" target="_blank" rel="noopener">需要較大畫面時，另開完整百科 ↗</a></p></details></section>
<section class="card" id="prototype-versions"><h2>prototype master、Git main、正式環境</h2><p>第 5 步，UIUX 組長接受這輪設計且相關規則／案例一致、檢查通過，明確授權後可升 prototype master；不用等工程完成。紀錄接受人／日期、來源版本、接受範圍、驗證及保留未決事項。影響本輪且無法隔離的阻擋須先解決。</p><div class="scroll"><table><tr><th>名稱</th><th>意義</th><th>誰處理</th></tr><tr><td>prototype master</td><td>接受的設計基準，不代表工程已完成</td><td>UIUX 組長接受與授權；AI／維護者整理升版</td></tr><tr><td>Git main</td><td>repo 主分支，不等於部署或畫面接受</td><td>依團隊既有 PR／合併權責</td></tr><tr><td>正式環境</td><td>工程實作、測試與獲准部署後的產品</td><td>依開發／測試與發布既有流程</td></tr></table></div>'''
html+=f'''<details><summary>查舊基準／原始附件（平常不用開）</summary><p>{e(b['title'])}：{e(b['status'])}</p><a href="prototype/{e(b['path'])}">prototype master</a> · <a href="prototype/source/prototype_1123.html">原始 source</a> · <a href="prototype/master/ACCEPTANCE.md">目前接受紀錄</a></details><p><a href="docs/collaboration/version-and-handoff.md">完整升版規則</a></p></section>'''
html+='''<details id="repo"><summary>維護者才需要的 repo 地圖</summary><p>docs/features 是規則；prototype/working 是畫面；docs/examples 是交付包；docs/validation 是案例；skills 是 AI 工作手冊。人類只需要這個工作台。</p><p><a href="docs/collaboration/team-workflow.md">Mermaid 流程與交接表</a> · <a href="docs/collaboration/biweekly-workflow.md">雙週時間安排</a></p></details><div id="copy-status" role="status"></div></main><footer>工作台是操作導覽；不替代真實任務、部署或測試紀錄。小題可連做，每人每週 2–3 小時，先縮範圍再減必要驗證。</footer><script>
const flowLinks=document.querySelectorAll('.flow-nodes a');
function reflectFlowLocation(){flowLinks.forEach(a=>{if(a.hash===location.hash)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});const t=document.getElementById(location.hash.slice(1));if(t?.tagName==='DETAILS')t.open=true;}
window.addEventListener('hashchange',reflectFlowLocation);reflectFlowLocation();
document.getElementById('role-filter').addEventListener('change',e=>{document.querySelectorAll('[data-owner]').forEach(n=>n.classList.toggle('selected',n.dataset.owner===e.target.value));const ids=[...document.querySelectorAll('details[data-owner]')].filter(n=>n.dataset.owner===e.target.value).map(n=>n.id.replace('step-',''));document.getElementById('role-status').textContent=e.target.value==='all'?'顯示全部角色':'你主責：'+ids.join('、')+'；其他交接仍保留';});
function loadWiki(id){const p=document.getElementById('wiki-panel'),f=document.getElementById('wiki-frame');p.open=true;f.src=f.dataset.src+(id?'#'+id:'');document.getElementById('wiki').scrollIntoView({block:'start'});}
document.getElementById('wiki-panel').addEventListener('toggle',()=>{const f=document.getElementById('wiki-frame');if(document.getElementById('wiki-panel').open&&!f.getAttribute('src'))f.src=f.dataset.src;});
document.querySelectorAll('[data-wiki]').forEach(b=>b.addEventListener('click',()=>loadWiki(b.dataset.wiki)));
function copyFallback(source,button){const field=document.createElement('textarea');field.value=source.textContent;field.style.position='fixed';field.style.opacity='0';document.body.append(field);field.select();let copied=false;try{copied=document.execCommand('copy');}catch{}field.remove();button.focus();if(!copied){const range=document.createRange();range.selectNodeContents(source);const s=getSelection();s.removeAllRanges();s.addRange(range);}return copied;}
document.querySelectorAll('[data-copy]').forEach(b=>{b.hidden=false;b.addEventListener('click',async()=>{const p=document.getElementById(b.dataset.copy);let ok=false;try{if(navigator.clipboard){await navigator.clipboard.writeText(p.textContent);ok=true;}}catch{}if(!ok)ok=copyFallback(p,b);b.textContent=ok?'已複製':'已選取文字';document.getElementById('copy-status').textContent=b.textContent;});});
</script></body></html>'''
(ROOT/'index.html').write_text(html)
def redirect(path,target):
 aliases=['workflow','skills','handoff','cases','f01-example','repo','prototype-versions','phase-1','phase-2','phase-3','promotion','wiki']
 body=''.join(f'<span id="{a}"></span>' for a in aliases)
 mapping={'phase-1':'step-1','phase-2':'step-3','phase-3':'step-4','promotion':'prototype-versions','cases':'handoff'}
 page='<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tutoref 入口已整合</title></head><body>'+body+f'<p>教學、目前原型、小百科已整合到同一個工作台。</p><a href="{target}">前往團隊工作台</a><script>const map={json.dumps(mapping)};const id=location.hash.slice(1);location.replace({json.dumps(target)}+(id?"#"+(map[id]||id):""));</script></body></html>'
 (ROOT/path).write_text(page)
redirect('docs/collaboration/team-guide.html','../../index.html')
redirect('prototype/index.html','../index.html')
print('Built one team hub + Mermaid workflow + two compatibility redirects; prototype unchanged')
