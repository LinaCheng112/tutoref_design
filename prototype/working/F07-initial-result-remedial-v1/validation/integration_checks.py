"""F07 integration regressions: cutoffs, role guards, stale forms and product UI.
Run with Python Playwright and CHROME_PATH; all data stays in a local file page.
"""
from pathlib import Path
import os, json, sys, hashlib
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
html = HERE.parent / 'prototype.html'
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/tmp/tutoref-f07-integration')
out.mkdir(parents=True, exist_ok=True)
checks = []
def check(name, value, rule):
    checks.append({'name': name, 'result': 'Pass' if value else 'Fail', 'basis': rule})
    print(('PASS ' if value else 'FAIL ') + name)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None)
    page = browser.new_page(viewport={'width': 1440, 'height': 960})
    errors=[]
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(html.as_uri())
    ev=page.evaluate
    def fixture():
        ev("""() => {
          closeAllOverlays(); f07SetStage('done');
          state.resultsPublished['總驗'] = false;
          state.submissions['總驗']['電光'].ids = state.submissions['總驗']['電光'].ids.filter(id => id !== 3);
          ui.persona = 'parent'; ui.familyRound='總驗';
          f01Now = () => f01Time(state.schedule.finalSubmit) - 1;
          go('family', {familyRound:'總驗'});
        }""")
    check('default product page hides stage tools', not page.locator('#stageSel').is_visible(), 'F01-R20')
    ev("ui.roundStep['初驗']='progress';render()")
    check('simulation buttons stay outside product UI', page.locator('.proto:visible').count()==0, 'F01-R20')
    fixture()
    check('late eligible lesson is not already submitted', ev("finalEligible(lessonById(3)) && !isSubmitted(lessonById(3),'總驗')"), 'fixture precondition')
    check('supplement available before deadline', page.get_by_role('button', name='補送電光家總驗', exact=True).is_visible(), 'F07-R13 + F01-R16')
    before=ev("JSON.stringify(submission('總驗','電光').ids)")
    page.get_by_role('button', name='補送電光家總驗', exact=True).click()
    ev("f01Now = () => f01Time(state.schedule.finalSubmit)")
    page.locator('#confirmGo').click()
    check('crossing deadline during confirmation preserves saved submission', ev("JSON.stringify(submission('總驗','電光').ids)")==before, 'F01-R16/R17')
    check('rejected write does not display success', '截止' in page.locator('#toast').inner_text() and '已補送' not in page.locator('#toast').inner_text(), 'F01-R16; functional correctness')
    ev('render()')
    check('supplement CTA absent at exact cutoff', page.get_by_role('button', name='補送電光家總驗', exact=True).count()==0, 'F01-R14/R16')
    check('direct submission also rejected at cutoff', ev("doSubmitFamily('總驗','電光',me().name)")==0 and ev("JSON.stringify(submission('總驗','電光').ids)")==before, 'F01-R16')
    # Use the existing global schedule UI; no per-lesson cutoff override.
    ev("window.f07FixedNow=f01Now();f01Now=()=>window.f07FixedNow;ui.persona='leader';go('settings')")
    page.locator('#f01_finalSubmit').fill('2027-01-19T23:59')
    ev('f01SaveSchedule()')
    check('global complete schedule can reopen final submission after old cutoff', ev("state.schedule.finalSubmit==='2027-01-19T23:59' && f01Gate('submit','總驗')===''") , 'F07-R19 + F01-R14/R17')
    ev("ui.persona='parent';go('family',{familyRound:'總驗'});openSubmitFamily()")
    page.locator('#confirmGo').click()
    check('supplement uses adjusted global schedule and preserves prior lessons', ev("isSubmitted(lessonById(3),'總驗') && submission('總驗','電光').ids.includes(2)"), 'F07-R19; no per-lesson exception')
    fixture()
    ev('openSubmitFamily()')
    ev("state.term='27 夏'")
    page.locator('#confirmGo').click()
    check('old-term confirmation rejected without changing submission', ev("JSON.stringify(submission('總驗','電光').ids)")==before and '切換期別' in page.locator('#toast').inner_text(), 'F01-R13')
    fixture()
    page.get_by_role('button', name='補送電光家總驗', exact=True).click()
    page.locator('#confirmGo').click()
    ids=ev("submission('總驗','電光').ids")
    check('before-cutoff supplement appends once and keeps previous lessons', 3 in ids and all(x in ids for x in json.loads(before)) and len(ids)==len(set(ids)), 'F07-R13 + F01-R16')
    ev("f01Now = () => f01Time(state.schedule.finalSubmit) + 60000")
    check('R2 has no deadline while final submission remains closed', ev("f01Gate('submit',R2)==='' && f01Gate('submit','總驗')!==''"), 'F07-R12; F01-R16')
    ev("state.schedule.initialSubmit=''")
    check('R2 does not bypass complete schedule prerequisite', ev("f01Gate('review',R2)!==''"), 'F01-R11; F07-R12 only removes cutoff')
    ev("closeAllOverlays();f07SetStage('result');ui.persona='leader';go('admin-review',{adminTab:'初驗'});openRemedial()")
    page.locator('#confirmGo').click()
    ev("f01Now = () => f01Time(state.schedule.finalReview)+60000;ui.persona='parent';go('family',{familyRound:R2});openSubmitFamily()")
    page.locator('#confirmGo').click()
    check('R2 can actually submit after final deadlines', ev("isSubmitted(lessonById(3),R2)"), 'F07-R11/R12; confirmed core only')
    ev("ui.persona='leader';autoAssign(R2,2);publishTasks(R2)")
    ev("""() => {
      const names=assignedNames(lessonById(3),R2);
      const who=Object.entries(PERSONAS).find(([key,v])=>v.member && names.includes(v.member) && ['reviewer','parent-reviewer','writer-reviewer'].includes(key));
      if(!who)throw Error('No reviewer persona in fixture');
      ui.persona=who[0];go('tasks',{taskRound:R2});openWorkspace(3,R2);
    }""")
    page.locator('#rvForm textarea[data-note]').first.fill('截止後的補驗草稿測試')
    ev('saveDraftWs()')
    check('R2 can save a real reviewer draft after final deadlines', ev("!!recordOf(R2,3,me().name)?.draft && !recordOf(R2,3,me().name)?.submitted"), 'F06-R1; F07-R11/R12')
    page.locator('#rvForm input[data-item]').first.check()
    ev('completeWs()')
    page.locator('#confirmGo').click()
    check('R2 reviewer completion is not gated by final deadline', ev("recordOf(R2,3,me().name)?.submitted===true"), 'F07-R11/R12')
    ev("f07SetStage('result');ui.persona='writer';go('tasks')")
    snap=ev("JSON.stringify([state.results,state.resultLog,state.publications,state.remedial,state.announcements])")
    ev("""() => {
      setResultValue('初驗',2,'補驗'); lockResults('初驗',[2]);
      applyLock('初驗',2); openUnlock('初驗',2); openResultLog('初驗',2);
      openCorrectionPublish('初驗'); openRemedial();
      const a=state.announcements.find(a=>a.delivery?.failed.length); if(a)retryDelivery(a.id);
    }""")
    check('non-manager actions cannot mutate result, remedial or delivery data', ev("JSON.stringify([state.results,state.resultLog,state.publications,state.remedial,state.announcements])")==snap, 'F07-R1/R2/R5; F08-R1')
    check('non-manager cannot open audit drawer or management dialogs', not ev("$('drawer').classList.contains('open') || $('confirm').classList.contains('open')"), 'F07-R1/R2')
    ev("ui.persona='leader';go('admin-review',{adminTab:'初驗'});ui.roundStep['初驗']='results';render();openUnlock('初驗',2)")
    page.locator('#unlockReason').fill('本機測試更正理由')
    ev("ui.persona='writer'")
    page.locator('#confirmGo').click()
    check('identity change while confirmation is open cannot unlock', ev("resultOf('初驗',2).confirmed"), 'F07-R2; existing F01 actor-context guard')
    ev("closeAllOverlays();f07SetStage('result');ui.persona='leader';go('admin-review',{adminTab:'初驗'});ui.roundStep['初驗']='results';render()")
    page.wait_for_timeout(3300)
    page.screenshot(path=str(out/'results-desktop.png'))
    page.set_viewport_size({'width':390,'height':844})
    page.screenshot(path=str(out/'results-mobile.png'))
    ev("window.scrollTo(0,$('main').getBoundingClientRect().top+window.scrollY-65)")
    page.screenshot(path=str(out/'results-mobile-main.png'))
    check('new bulk action bar hidden until selection', page.locator('.selbar').count()==0, 'shared selection pattern; UI observation only')
    check('no browser runtime errors', not errors, 'runtime')
    browser.close()
report={'artifact_sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'environment':'Local Chrome + Playwright; synthetic data; test-only clock overrides','checks':checks,'errors':errors,'limitations':['No live backend, real mail or concurrency verification','Working design acceptance pending; M4 and DQ-005 remain Open; no backend verification']}
(out/'integration-results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(f'{sum(x["result"]=="Pass" for x in checks)}/{len(checks)} integration checks passed')
if errors or any(x['result']!='Pass' for x in checks):raise SystemExit(1)
