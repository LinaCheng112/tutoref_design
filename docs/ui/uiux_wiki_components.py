# -*- coding: utf-8 -*-
"""Original, inert mini interfaces for the beginner wiki; no external assets."""
from html import escape

def h(value):
    return escape(str(value), quote=True)

def render_node(n):
    kind = n['type']
    if kind == 'text':
        assert n.get('style','body') in ('body','heading','muted','strong','price','label')
        return f'<div class="mock-text mock-{h(n.get("style","body"))}">{h(n["text"])}</div>'
    if kind == 'button':
        assert n.get('level','primary') in ('primary','secondary','tertiary','danger')
        return f'<span class="mock-button mock-{h(n.get("level","primary"))}{" mock-tiny" if n.get("small") else ""}">{h(n["text"])}</span>'
    if kind == 'field':
        label = f'<div class="mock-label">{h(n["label"])}</div>' if n.get('label') else ''
        value = n.get('value') or n.get('placeholder') or '請輸入'
        error = f'<div class="mock-error">! {h(n["error"])}</div>' if n.get('error') else ''
        return f'<div class="mock-field">{label}<div class="mock-input{" has-error" if error else ""}">{h(value)}</div>{error}</div>'
    if kind in ('row','group'):
        children = ''.join(render_node(c) for c in n['children'])
        title = f'<div class="mock-group-title">{h(n["title"])}</div>' if kind=='group' else ''
        return f'<div class="mock-{kind}">{title}{children}</div>'
    if kind == 'notice':
        assert n.get('tone','neutral') in ('neutral','error','success','warning')
        return f'<div class="mock-notice tone-{h(n.get("tone","neutral"))}">{h(n["text"])}</div>'
    if kind == 'check':
        return f'<div class="mock-check"><span class="mock-checkbox{" checked" if n.get("checked") else ""}">{"✓" if n.get("checked") else ""}</span><span>{h(n["text"])}</span></div>'
    if kind == 'gap':
        return f'<div class="mock-gap {"large" if n.get("size")=="large" else "small"}"></div>'
    if kind == 'product':
        return f'''<div class="mock-product"><div class="mock-photo" aria-hidden="true"><svg viewBox="0 0 64 70"><path d="M23 26V19c0-13 18-13 18 0v7" fill="none" stroke="#7a8c91" stroke-width="4"/><path d="M13 24h38l3 36H10z" fill="#9dadae"/><path d="M19 39h26v12H19z" fill="#e4e9e5"/><path d="M15 25L49 8" stroke="#60787c" stroke-width="4"/></svg></div><div><div class="mock-product-name">{h(n['title'])}</div><div class="mock-muted">{h(n['detail'])}</div><div class="mock-product-price">{h(n['price'])}</div></div></div>'''
    raise ValueError(f'Unsupported UI node: {kind}')

def render_comparison(e):
    c=e['comparison']
    blocks=[]
    for side,label,sub in [('bad','不佳示範','在此情境容易造成問題'),('good','改善示範','較符合此情境的任務')]:
        state=c[side]
        assert state.get('class','') in ('','equal-priority','ragged','crowded','dense-type','low-contrast','color-only')
        ui=''.join(render_node(n) for n in state['nodes'])
        blocks.append(f'''<figure class="comparison-side side-{side}"><figcaption><b>{label}</b><span>{sub}</span></figcaption><div class="demo-ui {h(state.get('class',''))}" role="img" aria-label="{h(label+'：'+c['scene']+'。'+(c['bad']['issue'] if side=='bad' else '；'.join(c['changes'])))}"><div class="mock-top"><span>NORTH / DEMO</span><span aria-hidden="true">•••</span></div><div class="mock-surface">{ui}</div></div></figure>''')
    changes=''.join(f'<li>{h(v)}</li>' for v in c['changes'])
    return f'''<section class="visual-lesson" aria-label="{h(e['title'])}的介面對照"><div class="visual-lesson-head"><span class="eyebrow">先看介面，再看原因</span><h3>{h(c['scene'])}</h3><p><strong>使用者要做：</strong>{h(c['goal'])}</p><p class="compare-focus">比較重點：{h(c['focus'])}</p></div><div class="comparison-grid">{''.join(blocks)}</div><div class="comparison-reason"><div><h4>左邊卡在哪裡？</h4><p>{h(c['bad']['issue'])}</p></div><div><h4>右邊具體改了什麼？</h4><ul>{changes}</ul></div></div><p class="comparison-boundary"><strong>適用邊界：</strong>{h(c['boundary'])}</p><p class="demo-note">原創教學示意，非來源截圖；控制項不執行真實操作。「改善」限於上述任務，不代表所有情境的唯一正解。</p></section>'''

DEMO_CSS = r'''
.visual-lesson{margin:0 0 26px!important;border-bottom:1px solid #d9e0d7;padding-bottom:26px}.visual-lesson-head{margin:0 0 16px}.visual-lesson-head h3{font-size:21px!important;margin:5px 0 9px!important}.visual-lesson-head p{font-size:13px!important;margin:3px 0!important}.compare-focus{color:#5c6e64}.comparison-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}.comparison-side{margin:0;min-width:0}.comparison-side figcaption{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:11px;margin:0 0 9px}.comparison-side figcaption b{font-size:13px}.side-bad figcaption b{color:#8d3e38}.side-good figcaption b{color:#276046}.comparison-side figcaption span{color:#627168;font-size:10px}
.demo-ui{font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Microsoft JhengHei",sans-serif;border:1px solid #d5dce1;border-radius:12px;background:#fff;color:#263744;overflow:hidden;box-shadow:0 4px 15px #29435708;text-align:left;min-height:240px}.mock-top{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;background:#f3f5f8;border-bottom:1px solid #e4e9ee;color:#62717e;font-size:9px;letter-spacing:.08em}.mock-surface{padding:18px;display:flex;flex-direction:column;gap:12px}.mock-text{font-size:12px;line-height:1.75;overflow-wrap:anywhere}.mock-heading{font-size:18px;font-weight:750;line-height:1.4}.mock-muted{font-size:10px;line-height:1.65;color:#65727e}.mock-strong{font-weight:750}.mock-price{font-size:25px;line-height:1.3;font-weight:750}.mock-label,.mock-group-title{font-size:10px;font-weight:700;margin-bottom:5px}.mock-group{padding:12px;border:1px solid #dbe3eb;border-radius:8px;display:flex;flex-direction:column;gap:10px;background:#fcfdff}.mock-group-title{margin:0;font-size:11px}.mock-row{display:flex;align-items:center;justify-content:space-between;gap:10px;min-width:0}.mock-row>.mock-field{flex:1;min-width:0}.mock-row>.mock-button{flex:1;min-width:0}.mock-button{display:block;min-height:34px;padding:8px 11px;text-align:center;background:#2e60b6;color:white;border:1px solid #2e60b6;border-radius:7px;font-size:11px;font-weight:650;line-height:1.5;overflow-wrap:anywhere}.mock-button.mock-secondary{background:white;color:#2e5278;border-color:#a9bbcc}.mock-button.mock-tertiary{background:transparent;color:#2e5278;border-color:transparent;text-decoration:underline;text-underline-offset:3px}.mock-button.mock-danger{background:#a43d3d;border-color:#a43d3d;color:white}.mock-button.mock-tiny{min-height:0;flex:0!important;width:16px;padding:0;font-size:9px;border-radius:2px;line-height:14px}.mock-field{min-width:0}.mock-input{font-size:11px;line-height:1.5;padding:8px 9px;border:1px solid #b6c4d2;border-radius:6px;background:white;min-height:32px;overflow-wrap:anywhere}.mock-input.has-error{border-color:#a64141}.mock-error{color:#9f3030;font-size:9px;line-height:1.6;margin-top:5px}.mock-notice{padding:10px 11px;background:#eef2f8;border:1px solid #dae2ee;color:#4b5e76;border-radius:6px;font-size:10px;line-height:1.7}.tone-error{background:#fbefef;border-color:#e4bcbc;color:#973e3e}.tone-warning{background:#fff5df;border-color:#e8d09d;color:#77561f}.tone-success{background:#eaf4ed;border-color:#bbd5c5;color:#31664a}.mock-check{display:flex;gap:8px;align-items:flex-start;font-size:11px;line-height:1.6}.mock-checkbox{display:inline-grid;place-items:center;width:15px;height:15px;min-width:15px;margin-top:2px;border:1px solid #8a9db0;border-radius:3px;background:white;font-size:10px;color:white}.mock-checkbox.checked{background:#2e60b6;border-color:#2e60b6}.mock-product{display:flex;gap:12px;align-items:center;padding:9px 0}.mock-photo{background:#edf1ed;border-radius:8px;width:66px;height:80px;flex-shrink:0;padding:6px}.mock-photo svg{width:100%;height:100%;display:block}.mock-product-name{font-size:13px;font-weight:700;line-height:1.6}.mock-product-price{font-size:12px;font-weight:700;margin-top:7px}.mock-gap.large{height:24px}.mock-gap.small{height:2px}
.demo-ui.equal-priority .mock-heading,.demo-ui.equal-priority .mock-text{font-size:14px;font-weight:600;color:#384b5c}.demo-ui.ragged .mock-row{justify-content:flex-start}.demo-ui.ragged .mock-row:nth-child(2){margin-left:9px;gap:9px}.demo-ui.ragged .mock-row:nth-child(3){margin-left:25px;gap:55px}.demo-ui.ragged .mock-row:nth-child(4){margin-left:0;gap:25px}.demo-ui.crowded .mock-surface{padding:3px;gap:2px}.demo-ui.dense-type .mock-text{font-size:10px;line-height:1.12}.demo-ui.dense-type .mock-heading{font-size:13px;font-weight:400}.demo-ui.low-contrast .mock-text{color:#b7c0c9}.demo-ui.low-contrast .mock-button{background:#b5cbef;border-color:#b5cbef;color:#fff}.demo-ui.color-only .mock-input{border:2px solid #a64141}
.comparison-reason{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:18px}.comparison-reason h4{font-size:12px;margin:0 0 6px;color:#3c5749}.comparison-reason p,.comparison-reason li{font-size:12px!important;line-height:1.85!important}.comparison-reason ul{margin:0;padding-left:18px}.comparison-boundary{font-size:12px!important;line-height:1.8!important;padding:12px 14px;background:#f6f5ee;border-radius:8px;margin-top:15px!important}.demo-note{font-size:10px!important;color:#64736b;line-height:1.7!important;margin-top:9px!important}.principle-map{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:22px}.principle-map div{background:#f3f6ef;padding:8px 12px;font-size:12px;border-radius:7px}.principle-map b{display:block;color:#315c42}.source-file{color:#496048;font-weight:600}.entry-body .text-case{margin-top:22px}.source-locations{font-size:11px;color:#5d6c62;display:block;margin-top:4px}
@media(max-width:900px){.comparison-grid,.comparison-reason{grid-template-columns:1fr}.comparison-side figcaption{margin-top:5px}.demo-ui{min-height:200px}.principle-map{grid-template-columns:1fr}}
@media print{.comparison-grid{grid-template-columns:1fr 1fr}.visual-lesson{break-inside:avoid}.comparison-reason{grid-template-columns:1fr 1fr}.mock-surface{padding:12px}.demo-ui{box-shadow:none}}
'''
