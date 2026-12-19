# -*- coding: utf-8 -*-
"""Build human HTML and scoped AI Markdown from the canonical wiki data."""
from pathlib import Path
from html import escape
import json
import os
from uiux_wiki_components import render_comparison, DEMO_CSS

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'uiux-wiki.entries.json').read_text())
entries, sources = data['entries'], data['sources']
ids = {e['id'] for e in entries}
assert len(ids) == len(entries)
for e in entries:
    assert all(x in ids for x in e['related'])
    assert all(x in sources for x in e['sources'])
    assert e.get('comparison'), f"Missing visual comparison: {e['id']}"

def h(value):
    return escape(str(value), quote=True)

categories = list(dict.fromkeys(e['category'] for e in entries))
names = {e['id']: e['title'] for e in entries}
def source_html(s, e):
    source=sources[s]
    title=f'<a href="{h(source["url"])}" target="_blank" rel="noopener noreferrer">{h(source["title"])} ↗</a>' if source.get('url') else f'<span class="source-file">{h(source["title"])}</span>'
    pages=e.get('source_locations',{}).get(s,[])
    location=f'<span class="source-locations">PDF 實際頁次：{", ".join(map(str,pages))}；原檔未附於 repo。</span>' if pages else ''
    return f'<li>{title}<span class="source-type">{h(source["type"])}</span>{location}</li>'

cards = []
for i, e in enumerate(entries, 1):
    refs = ''.join(source_html(s,e) for s in e['sources'])
    related = ''.join(f'<a href="#{h(s)}">{h(names[s])} <span aria-hidden="true">↗</span></a>' for s in e['related'])
    tags = ''.join(f'<span class="keyword">{h(s)}</span>' for s in e['keywords'])
    prompt = f'請用「{e["title"]}」帶我分析＿＿（功能名稱或規格路徑）。先說明使用者可能的困難、改善建議、原因與取捨，再一次列出需要我決定的問題。教學放在對話；新增原型說明文字前先提案讓我確認。'
    visual = render_comparison(e)
    principle_map = '<div class="principle-map">'+''.join(f'<div><b>{h(a)}</b>{h(b)}</div>' for a,b in e['principle_map'])+'</div>' if e.get('principle_map') else ''
    cards.append(f'''<article class="entry" id="{h(e['id'])}" data-category="{h(e['category'])}">
<details><summary tabindex="0"><span class="entry-number">{i:02d}</span><span class="entry-heading"><span class="entry-meta">{h(e['category'])} <span aria-hidden="true">·</span> {h(e['kind'])}</span><span class="entry-title">{h(e['title'])}</span><span class="english" lang="en">{h(e['english'])}</span><span class="brief">{h(e['brief'])}</span></span><span class="expand-icon" aria-hidden="true">＋</span></summary>
<div class="entry-body">{visual}{principle_map}<div class="explain-grid"><section><h3>換個比喻想想</h3><p>{h(e['analogy'])}</p></section><section><h3>什麼時候派得上用場</h3><p>{h(e['when'])}</p></section></div>
<section class="case"><span class="eyebrow">TUTOREF · 設計思考範例，非新產品決議</span><h3>把原則放回實際情境</h3><p>{h(e['example'])}</p></section>
<section class="boundary"><h3>別這樣套用</h3><p>{h(e['caution'])}</p></section>
<section class="question"><h3>帶回討論的一個問題</h3><p>{h(e['question'])}</p><button type="button" class="copy-prompt" data-entry="{h(e['id'])}">複製延伸提問</button><label class="copy-fallback" hidden>可手動複製的提問<textarea readonly rows="4">{h(prompt)}</textarea></label><span class="copy-status" role="status"></span></section>
<section><h3>延伸關鍵字</h3><div class="keywords">{tags}</div></section><div class="entry-bottom"><section><h3>接著看</h3><div class="related">{related}</div></section><section><h3>原始來源與延伸閱讀</h3><ul class="sources">{refs}</ul><p class="source-note">概念為繁中摘要；例子與提問為本 repo 整理。來源連結會另開分頁。</p></section></div></div></details></article>''')

filters = '<button type="button" data-filter="all" aria-pressed="true">全部 <span>'+str(len(entries))+'</span></button>'
filters += ''.join(f'<button type="button" data-filter="{h(c)}" aria-pressed="false">{h(c)}</button>' for c in categories)
toc = ''.join(f'<li><a href="#{h(e["id"])}">{h(e["title"])}</a></li>' for e in entries)
template = r'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="給 Tutoref 團隊的 UIUX 入門詞典：白話解釋、設計例子、常見誤用、思考問題與原始來源。"><title>UIUX 入門小百科 · Tutoref</title>
<style>
:root{--paper:#f7f6f0;--white:#fff;--ink:#233a32;--muted:#5c6e64;--green:#215742;--line:#d9e0d7;--pale:#edf3eb;--sand:#f7efd9;--blue:#edf3f7;--shadow:0 8px 28px #2b47300a;font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Microsoft JhengHei",sans-serif;color:var(--ink);background:var(--paper);font-size:16px;line-height:1.8}
*{box-sizing:border-box}body{margin:0}a{color:var(--green);text-underline-offset:4px}button,input,textarea{font:inherit}button,a,input,summary,textarea{-webkit-tap-highlight-color:transparent}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible,textarea:focus-visible{outline:3px solid #a95d1c;outline-offset:4px}button{min-height:44px}a{overflow-wrap:anywhere}[hidden]{display:none!important}.skip{position:absolute;left:16px;top:-100px;padding:12px;background:white;z-index:20}.skip:focus{top:10px}
.site-header{border-bottom:1px solid var(--line);padding:18px 4vw;display:flex;align-items:center;justify-content:space-between;gap:20px;background:var(--paper)}.brand{font-size:19px;letter-spacing:-.03em;text-decoration:none;font-weight:800}.brand span{font-weight:400;font-size:13px;letter-spacing:.04em;margin-left:14px;color:var(--muted)}.version{font-size:12px;color:var(--muted)}
.layout{display:grid;grid-template-columns:236px minmax(0,960px);gap:52px;max-width:1320px;margin:auto;padding:42px 36px 80px}.rail{position:sticky;top:22px;align-self:start;max-height:calc(100vh - 44px);overflow:auto;padding-right:12px;scrollbar-width:thin}.rail h2{font-size:12px;letter-spacing:.12em;margin:0 0 12px;color:var(--muted)}.rail p{font-size:13px;margin:0 0 20px}.rail ol{list-style:none;padding:0;margin:0}.rail li a{display:block;padding:6px 8px;font-size:13px;text-decoration:none;border-radius:6px;min-height:36px}.rail li a:hover{background:#e7ede3}.rail li a[aria-current=true]{background:#dfebdf;color:#164632;font-weight:700}.rail details summary{cursor:pointer;font-size:13px;font-weight:700;margin-bottom:10px}.rail details[open] summary{margin-bottom:14px}
main{min-width:0}.eyebrow{font-size:11px;font-weight:700;letter-spacing:.12em;color:var(--muted)}.hero{padding:0 0 30px}.hero h1{font-size:clamp(32px,4vw,48px);letter-spacing:-.045em;line-height:1.25;margin:14px 0 20px;font-weight:750}.hero .lead{font-size:19px;line-height:1.8;max-width:690px;margin:0 0 16px}.hero .sub{font-size:14px;color:var(--muted);margin:0}.learning-note{border-left:3px solid #9cb09b;padding:8px 0 8px 18px;max-width:760px;margin:22px 0 0;font-size:14px}.learning-note p{margin:0}.learning-note strong{color:var(--green)}
.starter{border:1px solid var(--line);border-radius:14px;background:#edf1e7;padding:20px 22px;margin-bottom:28px}.starter h2{font-size:15px;margin:0 0 12px}.starter-links{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.starter-links a{display:flex;align-items:center;gap:12px;text-decoration:none;font-size:14px;min-height:52px;padding:8px 0}.starter-links b{display:grid;place-items:center;border:1px solid #a3b49c;border-radius:50%;font-size:12px;min-width:28px;height:28px}.starter-links small{display:block;font-size:12px;color:var(--muted)}
.library-tools{position:sticky;top:0;z-index:5;background:var(--paper);padding:14px 0 16px;border-bottom:1px solid var(--line);margin-bottom:20px}.search-label{display:block;font-size:13px;font-weight:700;margin-bottom:7px}.search-row{display:flex;gap:10px}.search-row input{width:100%;min-width:0;padding:12px 16px;border:1px solid #9eafa2;border-radius:10px;background:white;color:var(--ink)}.clear-search{border:1px solid var(--line);background:#fff;border-radius:9px;padding:8px 15px;white-space:nowrap;color:var(--green)}.filters{display:flex;gap:7px;flex-wrap:wrap;margin:14px 0 10px}.filters button{font-size:12px;border:1px solid var(--line);background:transparent;color:#405448;border-radius:24px;padding:7px 13px}.filters button[aria-pressed=true]{background:var(--green);border-color:var(--green);color:#fff}.filters span{margin-left:5px;font-size:11px}.result-line{display:flex;justify-content:space-between;gap:12px;align-items:center;font-size:12px;color:var(--muted)}.result-line button{border:0;background:none;color:var(--green);text-decoration:underline;text-underline-offset:3px;padding:4px;min-height:32px}.empty{background:white;border:1px dashed #9eafa2;padding:32px;border-radius:12px;margin:24px 0}.empty h2{font-size:20px;margin:0 0 8px}.empty p{font-size:14px}.empty button{background:var(--green);color:white;border:0;border-radius:8px;padding:8px 14px}
.entry{background:var(--white);border:1px solid var(--line);border-radius:14px;margin-bottom:14px;box-shadow:var(--shadow);scroll-margin-top:230px;overflow:hidden}.entry:target{border-color:#708e76;box-shadow:0 0 0 3px #dce8da}.entry summary{list-style:none;cursor:pointer;display:flex;align-items:flex-start;gap:18px;padding:24px 26px}.entry summary::-webkit-details-marker{display:none}.entry-number{font-size:13px;letter-spacing:.06em;color:#526e56;min-width:26px;padding-top:4px}.entry-heading{flex:1;min-width:0}.entry-meta{display:block;font-size:11px;color:#657568;letter-spacing:.03em;margin-bottom:5px}.entry-title{display:block;font-weight:750;font-size:22px;letter-spacing:-.02em;line-height:1.4}.english{display:block;font-size:12px;color:var(--muted);margin-top:4px}.brief{display:block;font-size:14px;color:#435b4d;margin-top:10px;line-height:1.8}.expand-icon{color:var(--green);font-size:23px;line-height:1.3;min-width:22px}.entry details[open] .expand-icon{font-size:0}.entry details[open] .expand-icon:after{content:'−';font-size:23px}.entry details[open] summary{border-bottom:1px solid #e5e9e2;background:#fbfcf9}.entry-body{padding:25px 30px 30px 70px}.entry-body h3{font-size:13px;margin:0 0 7px;font-weight:750;color:#395b44}.entry-body p{font-size:14px;line-height:1.9;margin:0}.entry-body section{margin-bottom:22px}.explain-grid{display:grid;grid-template-columns:1fr 1fr;gap:28px}.entry-body .case{background:var(--pale);border-radius:10px;padding:20px}.case h3{font-size:16px;margin-top:5px}.case .eyebrow{font-size:10px}.boundary{border-left:3px solid #c5a661;padding:2px 0 2px 16px}.question{background:var(--blue);border-radius:10px;padding:18px 20px}.question p{font-weight:600;color:#354f60}.copy-prompt{margin-top:14px;border:1px solid #aabfca;border-radius:8px;color:#345367;background:white;font-size:12px;padding:8px 13px}.copy-status{font-size:12px;margin-left:12px;color:#3e6245}.copy-fallback{display:block;font-size:12px;margin-top:12px}.copy-fallback textarea{display:block;width:100%;margin-top:5px;border:1px solid #98adbd;border-radius:8px;padding:10px;font-size:13px;background:white;color:var(--ink)}.keywords{display:flex;gap:7px;flex-wrap:wrap}.keyword{font-size:12px;border:1px solid #d5dfd4;background:#f7f9f4;border-radius:6px;padding:3px 9px}.entry-bottom{display:grid;grid-template-columns:1fr 1.2fr;gap:24px;border-top:1px solid var(--line);padding-top:20px}.entry-bottom section{margin-bottom:0}.related{display:flex;flex-direction:column;gap:6px}.related a{font-size:13px}.sources{list-style:none;margin:0;padding:0}.sources li{font-size:12px;line-height:1.6}.source-type{display:block;font-size:11px;color:var(--muted);margin-top:5px}.entry-body .source-note{font-size:11px;line-height:1.6;color:var(--muted);margin-top:9px}.footer{border-top:1px solid var(--line);margin-top:36px;padding-top:24px;font-size:12px;color:var(--muted)}.footer p{margin:0 0 10px}.footer-links{display:flex;flex-wrap:wrap;gap:16px}.noscript{padding:12px 18px;border:1px solid var(--line);font-size:14px;background:white}
@media(max-width:1080px){.layout{grid-template-columns:190px minmax(0,1fr);gap:28px;padding:32px 24px}.entry-body{padding:24px}.entry summary{padding:22px}.entry-bottom{grid-template-columns:1fr}.starter-links{gap:8px}}
@media(max-width:760px){.layout{display:block;padding:24px 16px 56px}.rail{position:static;max-height:none;padding:0;margin-bottom:28px}.rail>h2,.rail>p{display:none}.rail details{border:1px solid var(--line);border-radius:10px;padding:12px 16px}.rail details summary{margin:0}.rail details[open] ol{max-height:260px;overflow:auto;padding-top:12px}.site-header{padding:15px 18px}.brand span{display:none}.version{font-size:10px}.hero h1{font-size:34px}.hero .lead{font-size:17px}.starter{padding:16px}.starter-links{grid-template-columns:1fr;gap:0}.starter-links a{padding:7px 0}.starter h2{margin-bottom:6px}.entry summary{padding:20px 17px;gap:12px}.entry-number{min-width:20px;font-size:11px}.entry-title{font-size:20px}.entry-body{padding:20px 18px}.explain-grid{grid-template-columns:1fr;gap:0}.entry-bottom{gap:20px}.entry{scroll-margin-top:265px}.filters{gap:6px}.filters button{padding:6px 10px}.search-row input{font-size:16px;padding:10px 12px}.search-row{gap:7px}.clear-search{padding:6px 10px;font-size:13px}.result-line{align-items:flex-start}.library-tools{padding-top:10px}.case,.question{padding:16px!important}}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
@media print{.site-header,.rail,.starter,.library-tools,.copy-prompt,.copy-fallback,.copy-status,.skip{display:none!important}.layout{display:block;padding:0;max-width:none}.hero h1{font-size:28px}.entry{box-shadow:none;break-inside:avoid;border:1px solid #ccc}.entry-body{padding:18px}body{background:white}.expand-icon{display:none}.entry summary{padding:16px}.entry-title{font-size:18px}.footer{break-before:auto}}
</style></head><body><a class="skip" href="#dictionary">跳到詞條搜尋</a>
<header class="site-header"><a class="brand" href="#top">Tutoref<span>團隊學習筆記 / DESIGN LIBRARY</span></a><span class="version">@@VERSION@@ · 來源查核 @@DATE@@</span></header>
<div class="layout" id="top"><aside class="rail" aria-label="百科目錄"><h2>從一個問題開始</h2><p>不用先學完整套理論。<br>遇到一個關鍵字，再查一篇。</p><details id="contents"><summary>全部 @@COUNT@@ 個詞條</summary><ol>@@TOC@@</ol></details></aside>
<main><section class="hero"><span class="eyebrow">DESIGN REASONING, SIDE BY SIDE</span><h1>UIUX 入門小百科</h1><p class="lead">同一個任務，兩種介面。<br>看懂哪裡卡住，再理解為什麼。</p><p class="sub">@@COUNT@@ 組介面對照：電商、訂單、付款與表單。<br>每篇都有具體修改、適用邊界與延伸問題。</p><div class="learning-note"><p><strong>這是學習工具，不是產品規格。</strong>左邊展示此情境的問題，右邊展示一種改善方式，不宣稱唯一正解。全部示意自行重做，不轉貼來源圖例。產品文案仍需另行確認。</p></div></section>
<section class="starter" aria-labelledby="start-title"><h2 id="start-title">第一次來，從這三個問題讀起</h2><div class="starter-links"><a href="#minimalist-design"><b>1</b><span>這段文字一定要放嗎？<small>必要資訊與極簡設計</small></span></a><a href="#mental-models"><b>2</b><span>使用者以為會發生什麼？<small>心智模型</small></span></a><a href="#system-status"><b>3</b><span>他知道現在做到哪了嗎？<small>系統狀態可見性</small></span></a></div></section>
<section class="library-tools" id="dictionary" aria-label="搜尋與分類"><label class="search-label" for="search">查一個詞，或輸入你遇到的問題</label><div class="search-row"><input id="search" type="search" placeholder="例如：說明太多、認知負荷、Hick、F01" autocomplete="off" aria-controls="entries"><button class="clear-search" id="clear">清除篩選</button></div><div class="filters" role="group" aria-label="依主題篩選">@@FILTERS@@</div><div class="result-line"><span id="result-count" role="status" aria-live="polite">@@COUNT@@ 個詞條 · 點開閱讀</span><button id="collapse-all" type="button">收合所有詞條</button></div></section>
<noscript><p class="noscript">JavaScript 未啟用：仍可使用目錄、展開詞條與原文連結；搜尋、篩選與複製功能需 JavaScript。</p></noscript>
<div class="empty" id="empty" hidden><h2>還沒有找到這個詞</h2><p>試試較短的中文、英文名稱，或先清除分類。也可以請 AI 用目前 wiki 的原則解釋你的情境。</p><button type="button" id="empty-clear">清除搜尋與分類</button></div>
<div id="entries">@@CARDS@@</div>
<footer class="footer"><p>以自訂繁中解釋與原創介面示意整理，不轉載原文圖表。查核日期 @@DATE@@。離線可讀；外部來源需連網。參考 Michael Filipiuk 的使用者提供 PDF，選讀頁碼列於相關詞條，原檔未重分發。</p><p>Apple HIG 是平台指引；電子書中的間距、行高與尺寸是設計經驗，不是通用定律。行為研究不能保證產品效果。新增 prototype 說明文字前，仍先確認文案及位置。</p><div class="footer-links"><a href="https://www.nngroup.com/articles/ten-usability-heuristics/" target="_blank" rel="noopener noreferrer">NN/g ↗</a><a href="https://lawsofux.com/" target="_blank" rel="noopener noreferrer">Laws of UX ↗</a><a href="https://developer.apple.com/design/human-interface-guidelines/design-principles" target="_blank" rel="noopener noreferrer">Apple 設計原則 ↗</a><a href="https://www.figma.com/resource-library/ui-design-principles/" target="_blank" rel="noopener noreferrer">Figma UI 設計原則 ↗</a></div></footer>
</main></div><script type="application/json" id="wiki-data">@@DATA@@</script>
<script>
const wiki=JSON.parse(document.getElementById('wiki-data').textContent);
const search=document.getElementById('search'),articles=[...document.querySelectorAll('.entry')];
const filterButtons=[...document.querySelectorAll('[data-filter]')];let activeCategory='all';
const norm=s=>String(s).normalize('NFKC').toLocaleLowerCase().trim();
const index=new Map(wiki.entries.map(e=>[e.id,norm([e.title,e.english,e.id,e.category,e.kind,e.brief,e.analogy,e.when,e.example,e.caution,e.question,...e.keywords,JSON.stringify(e.comparison||{})].join(' '))]));
function filter(){const q=norm(search.value);const words=q.split(/\s+/).filter(Boolean);let n=0;articles.forEach(a=>{const show=(activeCategory==='all'||a.dataset.category===activeCategory)&&words.every(w=>index.get(a.id).includes(w));a.hidden=!show;if(show)n++});filterButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===activeCategory)));document.getElementById('result-count').textContent=`${n} / ${wiki.entries.length} 個詞條${q||activeCategory!=='all'?' · 已套用篩選':' · 點開閱讀'}`;document.getElementById('empty').hidden=n!==0;}
function clearFilters(){search.value='';activeCategory='all';filter();}
search.addEventListener('input',filter);filterButtons.forEach(b=>b.addEventListener('click',()=>{activeCategory=b.dataset.filter;filter();}));
document.getElementById('clear').addEventListener('click',()=>{clearFilters();search.focus()});document.getElementById('empty-clear').addEventListener('click',()=>{clearFilters();search.focus()});
document.getElementById('collapse-all').addEventListener('click',()=>articles.forEach(a=>a.querySelector('details').open=false));
function openHash(scroll=true){let id;try{id=decodeURIComponent(location.hash.slice(1))}catch{return}const a=articles.find(a=>a.id===id);if(!a)return;clearFilters();a.querySelector('details').open=true;document.querySelectorAll('.rail a').forEach(l=>{if(l.hash===location.hash)l.setAttribute('aria-current','true');else l.removeAttribute('aria-current')});if(scroll){setTimeout(()=>{if(location.hash!=='#'+a.id)return;a.scrollIntoView({block:'start',behavior:'instant'});a.querySelector('summary').focus({preventScroll:true});},0);}}
window.addEventListener('hashchange',()=>openHash());document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{if(a.hash===location.hash)openHash()}));
document.querySelectorAll('.copy-prompt').forEach(b=>b.addEventListener('click',async()=>{const box=b.closest('.question'),t=box.querySelector('textarea'),status=box.querySelector('.copy-status'),label=box.querySelector('.copy-fallback');label.hidden=false;t.focus();t.select();status.textContent='請手動複製選取的文字';try{if(location.protocol==='file:'||!navigator.clipboard?.writeText)return;await navigator.clipboard.writeText(t.value);label.hidden=true;b.focus();status.textContent='已複製，可以貼回對話'}catch{/* The manual fallback remains usable without clipboard permission. */}}));
const contents=document.getElementById('contents');contents.open=window.matchMedia('(min-width:761px)').matches;
let printOpen=[];window.addEventListener('beforeprint',()=>{printOpen=articles.filter(a=>a.querySelector('details').open).map(a=>a.id);articles.forEach(a=>{a.hidden=false;a.querySelector('details').open=true})});window.addEventListener('afterprint',()=>{articles.forEach(a=>a.querySelector('details').open=printOpen.includes(a.id));filter()});
filter();openHash();window.addEventListener('load',()=>openHash());
</script></body></html>'''
html = (template.replace('@@DATE@@', h(data['verified_at']))
        .replace('@@VERSION@@',h(data['version']))
        .replace('@@COUNT@@', str(len(entries))).replace('@@TOC@@', toc)
        .replace('@@FILTERS@@', filters).replace('@@CARDS@@', '\n'.join(cards))
        .replace('@@DATA@@', json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')))
html=html.replace('</style>',DEMO_CSS+'\n</style>')
(ROOT / 'uiux-wiki.html').write_text(html)
print(f'Built uiux-wiki.html: {len(entries)} entries, offline HTML')

# A small route index plus one Markdown file per entry keeps runtime reading scoped.
reference_dir=ROOT.parents[1]/'skills'/'feature-refinement-mentor'/'references'/'uiux'
reference_dir.mkdir(parents=True,exist_ok=True)
wiki_relative=os.path.relpath(ROOT/'uiux-wiki.html',reference_dir)
index_lines=['# UIUX 學習參考：按需讀取索引','',
    '先依需求選主題，再只讀對應的 Markdown；不要預載全部詞條、HTML、JSON、PDF 或產生器。',
    '每次討論通常先讀最相關的一兩篇，只有跨主題審查才擴大。需要判斷實際畫面時再看該詞條 HTML／截圖。',
    '這些是設計參考，不是產品規則；新增產品說明文案仍須先確認。',
    '內容由 docs/ui/uiux-wiki.entries.json 產生，請勿直接修改生成檔。','',
    '| 遇到的關鍵字／問題 | 先讀 |','|---|---|']
def text_nodes(nodes,depth=0):
    lines=[]
    for n in nodes:
        typ=n['type'];prefix='  '*depth+'- '
        if typ=='field': lines.append(prefix+'欄位：'+(n.get('label') or '無可見標籤')+'｜值：'+(n.get('value') or n.get('placeholder') or '尚未輸入')+('｜錯誤：'+n['error'] if n.get('error') else ''))
        elif typ=='button': lines.append(prefix+'按鈕：'+n['text']+'（'+n.get('level','primary')+('，過小目標' if n.get('small') else '')+'）')
        elif typ in ('row','group'):
            lines.append(prefix+('同列' if typ=='row' else '群組：'+n['title']))
            lines+=text_nodes(n['children'],depth+1)
        elif typ=='product':lines.append(prefix+n['title']+'｜'+n['detail']+'｜'+n['price'])
        elif typ=='gap':lines.append(prefix+'間隔：'+n['size'])
        elif typ=='check':lines.append(prefix+('已勾選：' if n.get('checked') else '未勾選：')+n['text'])
        else:lines.append(prefix+n['text'])
    return lines
for e in entries:
    c=e['comparison'];name=e['id']+'.md'
    index_lines.append('| '+ '、'.join(e['keywords'][:3])+' | ['+e['title']+']('+name+') |')
    lines=[f'# {e["title"]} / {e["english"]}','',f'類型：{e["kind"]}；查核：{data["verified_at"]}',
        '本檔是按需閱讀的文字摘要；不包含 UI 的實際像素與 CSS，不能據此宣稱完成視覺檢查。','',
        '## 核心意思',e['brief'],'','## 適用與判斷',e['when'],'',f'比喻：{e["analogy"]}','',
        '## 具體介面對照',f'情境：{c["scene"]}。任務：{c["goal"]}。',f'比較重點：{c["focus"]}。','',
        '### 不佳示範（此情境）',*text_nodes(c['bad']['nodes']),'',f'問題：{c["bad"]["issue"]}','',
        '### 改善示範',*text_nodes(c['good']['nodes']),'','### 為什麼這樣改',*['- '+v for v in c['changes']],'',
        '## 適用邊界',c['boundary']+('\n\n'+e['caution'] if c['boundary']!=e['caution'] else ''),'','## 討論時的教法',
        '先提出建議與原因，再用下面的問題幫使用者思考；不要只丟術語、要求先找問題或先讀完百科。',
        e['question'],'','教學留在對話；新增／擴寫 prototype 的說明、提示、警告前，先提確切文字、位置與必要性，等使用者確認。','',
        '## 來源與延伸閱讀']
    for s in e['sources']:
        source=sources[s]
        line='- '+(f'[{source["title"]}]({source["url"]})' if source.get('url') else source['title']+'（使用者提供 PDF，未附原檔）')
        if e.get('source_locations',{}).get(s):line+='；PDF 實際頁次：'+', '.join(map(str,e['source_locations'][s]))
        lines.append(line)
    if e.get('principle_map'):lines+=['']+['- '+a+'：'+b for a,b in e['principle_map']]
    lines+=['',f'[人類版 HTML 對照]({wiki_relative}#{e["id"]})','', '[回到索引](index.md)','']
    (reference_dir/name).write_text('\n'.join(lines))
index_lines+=['',f'[完整人類版百科]({wiki_relative})','',
    '來源對照與選讀範圍：見 docs/ui/uiux-wiki.sources.md。',
    '不要把書中固定字級、1.6 倍行高、8 點格線、色彩聯想等經驗寫成跨平台硬性要求。','']
(reference_dir/'index.md').write_text('\n'.join(index_lines))
print(f'Built {len(entries)} scoped Markdown references + index')
