"""Verify the promoted master, original working equivalence and single hub entry.
Run from any directory with Python Playwright and CHROME_PATH set if needed.
This uses only local files, synthetic fixtures, test-only clock and clipboard stubs.
"""
from pathlib import Path
import hashlib,json,os,sys,subprocess,re
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[3]
MASTER=ROOT/'prototype/master/prototype.html'
WORKING=ROOT/'prototype/working/F07-initial-result-remedial-v1/prototype.html'
OUT=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else Path('/tmp/tutoref-f07-promotion')
OUT.mkdir(parents=True,exist_ok=True)
checks=[]
def check(name,value):
 checks.append({'name':name,'result':'Pass'if value else'Fail'});print(('PASS 'if value else'FAIL ')+name,flush=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
working_before=WORKING.read_bytes()
check('accepted working hash matches recorded 124-check artifact',sha(WORKING)=='670ccd5f1cda9ea1fa5798f9fcc811c12fec310e9abf97e60f852105278b5ed9')
normalize=lambda s:re.sub(r'<title>[^<]*</title>','<title>normalized</title>',s,count=1)
check('only title differs between master and accepted working',normalize(MASTER.read_text())==normalize(WORKING.read_text()))
subprocess.run([sys.executable,'-I',str(WORKING.parent/'build.py')],check=True)
check('pinned F01 baseline rebuild preserves accepted working bytes',WORKING.read_bytes()==working_before)
registry=json.loads((ROOT/'prototype/current.json').read_text())
check('registry current and baseline both point to promoted master',registry['current']['path']==registry['baseline']['path']=='master/prototype.html'and registry['current']['sha256']==sha(MASTER))
subprocess.run([sys.executable,str(ROOT/'docs/collaboration/validation/prepare-guide-checks.py'),str(OUT/'hub/index.html')],check=True)
errors=[]
with sync_playwright()as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_PATH')or None,args=['--no-sandbox'],timeout=60000)
 page=browser.new_page(viewport={'width':1440,'height':960});page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(MASTER.as_uri(),timeout=60000)
 check('actual master page identifies itself as F07 master',page.title()=='Tutoref Prototype Master｜F07・2026-12-20')
 check('default master renders result management without internal tools',page.locator('#main').inner_text().find('本期驗收管理')>=0 and not page.locator('#stageSel').is_visible()and page.locator('.proto:visible').count()==0)
 page.evaluate("f01Now=()=>new Date('2027-01-12T12:00').getTime();openRemedial()")
 page.locator('#confirmGo').click()
 check('actual master opens isolated remedial round',page.evaluate("state.remedial?.ids.join()==='3,8'&&ui.adminTab===R2&&state.resultsPublished['初驗']===true"))
 matrix=page.evaluate("""()=>{
 const fails=[];let n=0;
 const run=(tag,fn)=>{try{fn();n++;}catch(e){fails.push(tag+' :: '+e.message);}};
 for(const stage of Object.keys(STAGES)){
  f07SetStage(stage);
  for(const persona of Object.keys(PERSONAS)){
   ui.persona=persona;ui.familyView=null;
   for(const route of Object.keys(ROUTES)){
    if(!navAvailable(route))continue;
    run(`${stage}/${persona}/${route}`,()=>go(route));
    if(route==='family')for(const round of famRounds(famCtx().f))run(`${stage}/${persona}/family/${round}`,()=>{ui.familyRound=round;render();});
    if(route==='tasks')for(const round of roundsOn())run(`${stage}/${persona}/tasks/${round}`,()=>{ui.taskRound=round;render();});
    if(route==='admin-review')for(const [tab]of adminTabs()){
     run(`${stage}/${persona}/admin/${tab}`,()=>{ui.adminTab=tab;render();});
     if(tab!=='overview')for(const [step]of STEPS)if(stepAvail(tab,step))run(`${stage}/${persona}/admin/${tab}/${step}`,()=>{ui.roundStep[tab]=step;render();});
    }
    if(route==='ann')run(`${stage}/${persona}/ann/expand`,()=>{state.announcements.forEach(a=>ui.annExpanded.add(a.id));render();});
   }
  }
 }
 return{renders:n,failures:fails};
 }""")
 check('actual master role-round-route render matrix has no failures',matrix['renders']>0 and not matrix['failures'])
 page.goto((OUT/'hub/index.html').as_uri(),timeout=60000)
 page.wait_for_selector('#guide-test-results',timeout=60000)
 hub=json.loads(page.locator('#guide-test-results').inner_text())
 check('single hub interaction checks pass for master entry',len(hub['checks'])==17 and all(c.get('result')=='Pass'for c in hub['checks'])and not hub['errors'])
 check('hub links to accepted master without pending-working label',page.locator('#open-current').get_attribute('href')=='prototype/master/prototype.html'and'待設計接受'not in page.locator('#current-prototype').inner_text())
 check('no master or hub runtime errors',not errors)
 browser.close()
report={'date':'2026-12-20','scope':'F07 prototype master promotion; no Git main merge or deployment','working_content_commit':'9923cfa83dd163efa5c2ccaa8493d251f75668c5','working_sha256':sha(WORKING),'master_sha256':sha(MASTER),'checks':checks,'master_render_matrix':matrix,'hub':hub,'runtime_errors':errors,'builder_sha256':sha(WORKING.parent/'build.py'),'check_script_sha256':sha(Path(__file__)),'prior_working_evidence':'prototype/working/F07-initial-result-remedial-v1/validation/decision-review-summary.json','limitations':['Only browser title changed from the accepted working; 124 prior business checks remain working evidence, not claimed rerun on master','DQ-005/F02-B, M4 and announcement removal remain Open in the recorded scope','No backend, real mail/files, concurrency, dev, production, full accessibility or mobile usability acceptance']}
(OUT/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(f'{sum(x["result"]=="Pass"for x in checks)}/{len(checks)} promotion checks; {matrix["renders"]} renders; {len(hub["checks"])} hub checks',flush=True)
if any(c['result']!='Pass'for c in checks)or errors:raise SystemExit(1)
