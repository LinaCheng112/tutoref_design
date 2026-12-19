"""Rebuild the standalone working HTML from immutable source + scoped overlay."""
from pathlib import Path
import hashlib
import sys
sys.dont_write_bytecode = True
from polish import refine_master

base = Path(__file__).resolve().parent
baseline_source = base.parents[1] / 'source' / 'prototype_1123.html'
html = baseline_source.read_text()
assert hashlib.sha256(baseline_source.read_bytes()).hexdigest() == '45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5'
html = refine_master(html, base)
css = '''<style>
.f01-caption {margin:4px 0 0}
.f01-cycle-target {margin:0 0 16px}
.f01-cycle-target strong {display:block;font-size:24px;line-height:1.4;color:var(--b900)}
.f01-cycle-dialog h2 {font-size:19px;line-height:1.4;margin:0}
.f01-cycle-dialog h2:focus {outline:none}
.f01-cycle-dialog .db ul {padding-left:20px;margin:0 0 16px;line-height:1.8}
.f01-rounds {display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:16px 0}
.f01-round {min-width:0;border:1px solid var(--b200);border-radius:8px;padding:8px 16px 16px}
.f01-round legend {padding:0 8px;font-weight:700;color:var(--b700)}
.f01-date {display:block;margin-top:12px}
#f01ScheduleCard .ctl {min-height:44px}
#f01ScheduleCard [aria-invalid=true] {border-color:var(--alert)}
.f01-form-status {font-size:13px;color:var(--b700)}
.f01-save-row {display:flex;justify-content:flex-end;margin-top:16px}
.f01-cycle-dialog .x {min-width:44px;min-height:44px}
@media(max-width:700px){.f01-rounds{grid-template-columns:1fr}}
@media(max-width:600px){.protobar .small {display:none}.dialog .df {flex-wrap:wrap}.dialog .db {padding:16px}.ctl {max-width:100%}.main {min-width:0}}
</style>'''
html = html.replace('<title>Tutoref Prototype v15</title>', '<title>Tutoref F01｜開期流程工作副本</title>')
html = html.replace('</head>', css + '\n</head>')
html = html.replace('</body>', '<script>\n' + (base / 'members.js').read_text() + '\n' + (base / 'f01.js').read_text() + '\n</script>\n</body>')
(base / 'prototype.html').write_text(html)
print('Built F01 prototype.html; immutable source checksum verified')
