"""Open every stage x persona x page (and every round/step) and report JS errors."""
import sys, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, '..', 'prototype.html')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None, args=['--no-sandbox'])
    pg = b.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.path.abspath(path))
    pg.evaluate("f01Now = () => new Date('2027-01-12T12:00').getTime()")
    out = pg.evaluate("""() => {
      const fails = []; let n = 0;
      const tryR = (tag, fn) => { try { fn(); n++; } catch (e) { fails.push(tag + ' :: ' + e.message); } };
      for (const st of Object.keys(STAGES)) {
        f07SetStage(st);
        for (const pk of Object.keys(PERSONAS)) {
          ui.persona = pk; ui.familyView = null;
          for (const r of Object.keys(ROUTES)) {
            if (!navAvailable(r)) continue;
            tryR(`${st}/${pk}/${r}`, () => go(r));
            if (r === 'family') for (const rd of famRounds(famCtx().f)) tryR(`${st}/${pk}/family/${rd}`, () => { ui.familyRound = rd; render(); });
            if (r === 'tasks') for (const rd of roundsOn()) tryR(`${st}/${pk}/tasks/${rd}`, () => { ui.taskRound = rd; render(); });
            if (r === 'admin-review') for (const [k] of adminTabs()) { tryR(`${st}/${pk}/admin/${k}`, () => { ui.adminTab = k; render(); }); if (k !== 'overview') for (const [s] of STEPS) if (stepAvail(k, s)) tryR(`${st}/${pk}/admin/${k}/${s}`, () => { ui.roundStep[k] = s; render(); }); }
            if (r === 'ann') tryR(`${st}/${pk}/ann/expand`, () => { state.announcements.forEach(a => ui.annExpanded.add(a.id)); render(); });
          }
        }
      }
      return { n, fails };
    }""")
    print('renders:', out['n'], 'failures:', len(out['fails']))
    for f in out['fails'][:40]:
        print('  ', f)
    print('pageerrors:', errs[:10])
    b.close()

if out["fails"] or errs:
    raise SystemExit(1)
