"""Rebuild the standalone working HTML from immutable master + scoped overlay."""
from pathlib import Path
import hashlib

base = Path(__file__).resolve().parent
master = base.parents[1] / 'master' / 'prototype_1123.html'
html = master.read_text()
assert hashlib.sha256(master.read_bytes()).hexdigest() == '45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5'
css = '''<style>
.f01-demo {border:1px dashed #829887;background:#f0f6f2;border-radius:12px;padding:16px;margin-top:28px;font-size:14px;line-height:1.7}
.f01-demo summary {cursor:pointer;font-weight:700;color:#254d3a}
.f01-demo li {margin-bottom:6px}.f01-demo .row {gap:8px}
.dialog .db ul {padding-left:22px;line-height:1.75}
.ctl:focus-visible,.btn:focus-visible,summary:focus-visible {outline:3px solid #527e64;outline-offset:3px}
.f01-caption {margin:4px 0 0}
.f01-cycle-target {background:#eff5f1;border:1px solid #c6d8cc;border-radius:12px;padding:16px 20px;margin-bottom:18px}
.f01-cycle-target strong {display:block;font-size:28px;line-height:1.5;color:#254d3a;margin-top:4px}
.f01-cycle-dialog h2 {font-size:19px;line-height:1.4;margin:0}
.f01-cycle-dialog h2:focus {outline:none}
.f01-impact {display:grid;gap:14px}.f01-impact h3 {font-size:14px;margin:0 0 4px;color:#303d34}
.f01-impact p {font-size:14px;line-height:1.7;margin:0;color:#4b5550}
.f01-pending {border-left:4px solid #a96a11;background:#fff8e9;padding:12px 14px;margin-top:18px;font-size:14px;color:#64430c}
.f01-pending p {margin:4px 0 0;line-height:1.7}
.f01-irreversible {color:#842d2d;font-size:14px;margin:18px 0 16px}
.f01-cycle-dialog .btn.danger.solid:not(:disabled) {background:#9d3030;border-color:#9d3030;color:#fff}
.f01-rounds {display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:22px 0 14px}
.f01-round {min-width:0;border:1px solid #d8e1db;background:#fbfcfb;border-radius:12px;padding:8px 16px 16px}
.f01-round legend {padding:0 8px;font-weight:700;color:#254d3a}
.f01-date {display:block;margin-top:12px}.f01-date small {display:block;margin-top:6px;font-size:12px}
.f01-date .flabel .small {display:inline;font-size:12px}
#f01ScheduleCard .ctl {min-height:44px;background:#fff}
#f01ScheduleCard [aria-invalid=true] {border:2px solid #9d3030;background:#fff8f7}
.f01-form-status {font-size:14px;color:#384a3f;font-weight:600;line-height:1.7}
.f01-save-row {display:flex;align-items:center;justify-content:space-between;gap:18px;border-top:1px solid #e0e6e1;padding-top:16px}
#f01ScheduleCard .btn.primary {background:#27533e;border-color:#27533e;color:white;min-height:44px;flex-shrink:0}
.f01-proposal-note {font-size:12px;line-height:1.7;color:#675b75;margin:16px 0 0}
.f01-coach {border:1px dashed #8aa2b2;border-radius:12px;padding:16px 18px;margin:0 0 24px;background:#f3f7fa;color:#304654;font-size:14px;line-height:1.7}
.f01-coach-tag {font-size:12px;font-weight:700;letter-spacing:.04em;color:#4e687b}
.f01-coach p {margin:8px 0}.f01-coach summary {cursor:pointer;font-weight:600}
.f01-guide-button {color:#304654!important;background:#f3f7fa!important;border-color:#b8c9d5!important}
.f01-cycle-dialog .muted,#f01ScheduleCard .muted {color:#626b65}
.f01-cycle-dialog .x {min-width:44px;min-height:44px}
#f01ScheduleCard .chip.idle {color:#545f58}
#f01ScheduleCard,#f01Coach {scroll-margin-top:110px}
@media(max-width:700px){.f01-rounds{grid-template-columns:1fr}.f01-save-row{align-items:stretch;flex-direction:column}.f01-cycle-target strong{font-size:24px}.f01-coach{padding:14px}.f01-cycle-dialog .db{padding:16px}}
@media(max-width:600px){.f01-protobar select{max-width:145px}.f01-protobar .f01-guide-button{padding:6px 8px}.f01-protobar{gap:6px}}
@media(max-width:600px){.protobar .small {display:none}.dialog .df {flex-wrap:wrap}.dialog .db {padding:16px}.ctl {max-width:100%}.main {min-width:0}}
</style>'''
html = html.replace('<title>Tutoref Prototype v15</title>', '<title>Tutoref F01｜開期流程工作副本</title>')
html = html.replace('</head>', css + '\n</head>')
html = html.replace('</body>', '<script>\n' + (base / 'f01.js').read_text() + '\n</script>\n</body>')
(base / 'prototype.html').write_text(html)
print('Built F01 prototype.html; master checksum verified')
