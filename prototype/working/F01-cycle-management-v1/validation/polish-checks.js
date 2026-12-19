try {
 f01DemoReset();go('members');
 assert('leader seed uses team identity only',state.members.find(m=>m.name==='組長阿凱').identities.some(i=>i.family==='團本' && i.roles.join()==='教案組長'));
 role('leader');assert('team identity is not a teaching family',has('教案組長') && !me().families.includes('團本') && !navAvailable('family'));
 role('admin');startAddMember();
 const mainButton=t=>[...$('main').querySelectorAll('button')].find(b=>b.textContent===t);
 assert('team option disabled before selecting leader',mainButton('團本').disabled);
 mainButton('教案組長').click();
 assert('selecting leader selects team and excludes other families',ui.add.single.roles.join()==='教案組長' && ui.add.single.families.join()==='團本' && mainButton('團本').getAttribute('aria-pressed')==='true' && mainButton('電光').disabled);
 mainButton('撰寫者').click();
 assert('selecting teaching role clears incompatible team identity',!ui.add.single.roles.includes('教案組長') && !ui.add.single.families.includes('團本') && mainButton('團本').disabled);
 mainButton('教案組長').click();ui.add.single.name='團本試行組長';ui.add.single.email='team-pilot@example.com';renderMain();previewSingle();
 assert('leader preview has team-only role',ui.add.preview.length===1 && memberIdentityValid(ui.add.preview[0]) && ![...$('main').querySelectorAll('tr td .pill')].some(b=>b.textContent==='撰寫者'));
 openSendAuth();$('confirmGo').click();
 const team=state.members.find(m=>m.email==='team-pilot@example.com');
 assert('leader creation saves team identity',team && team.identities.length===1 && team.identities[0].family==='團本' && team.identities[0].roles.join()==='教案組長');
 go('members');ui.memberTab='團本';renderMain();assert('team filter and member display have no artificial team-family suffix',$('main').textContent.includes('團本試行組長') && !$('main').textContent.includes('團本家'));
 editMember(team.id);assert('editing team offers leader role only',[...$('modalBox').querySelectorAll('.pill')].every(b=>b.textContent==='教案組長'));
 const snapshot=JSON.stringify(team.identities);me3.rows[0].roles=['驗收者'];saveMember();assert('invalid team role cannot be saved',JSON.stringify(team.identities)===snapshot);closeModal();
 editMember(team.id);me3.rows.push({family:'電光',roles:['撰寫者'],orig:[],removed:false,isNew:true});renderMemberEdit();saveMember();
 assert('one person can keep team leader and separate teaching-family role',team.identities.some(i=>i.family==='團本' && i.roles.join()==='教案組長') && team.identities.some(i=>i.family==='電光' && i.roles.join()==='撰寫者'));
 editMember(team.id);const beforeInvalidEdit=JSON.stringify(team.identities);me3.rows.find(r=>r.family==='電光').roles=['教案組長'];saveMember();
 assert('ordinary family cannot save leader role',JSON.stringify(team.identities)===beforeInvalidEdit);closeModal();
 startAddMember();ui.add.preview=[{name:'不合法',email:'bad@example.com',family:'團本',source:'',roles:['撰寫者']}];renderMain();
 assert('invalid imported team-role combination is not sendable',previewCheck(ui.add.preview[0])[1]!=='done');
 openSendAuth();assert('direct send cannot bypass team-role constraint',!$('confirm').classList.contains('open'));
 assert('team was not added to lesson family definitions',FAMILIES.length===6 && !FAMILIES.includes('團本'));
 f01DemoReset();openCycle();
 assert('punctuation tutorial is removed while phrase remains',$('ntConfirm') && !$('f01PhraseHelp') && !$('modalBox').textContent.includes('請包含最後的全形驚嘆號'));
 assert('cycle confirmation has no custom colored target card',getComputedStyle($('modalBox').querySelector('.f01-cycle-target')).backgroundColor==='rgba(0, 0, 0, 0)');
 closeModal();role('leader');go('settings');
 const saveButton=[...$('main').querySelectorAll('button')].find(b=>b.textContent==='儲存時程');
 const sample=document.createElement('button');sample.className='btn primary';document.body.append(sample);
 assert('schedule action uses shared primary button styling',getComputedStyle(saveButton).backgroundColor===getComputedStyle(sample).backgroundColor);sample.remove();
 const audit=[],longCopy=new Set();
 for(const stage of Object.keys(STAGES)) {
   f01Building=true;try{f01Base.setStage(stage);}finally{f01Building=false;}
   state.schedule={initialSubmit:'2027-02-01T23:59',initialReview:'2027-02-05T23:59',finalSubmit:'2027-02-10T23:59',finalReview:'2027-02-15T23:59'};
   f01Now=()=>f01Time('2027-01-07T20:00');
   for(const persona of Object.keys(PERSONAS)) {
     ui.persona=persona;
     for(const route of Object.keys(ROUTES)) {
       if(!navAvailable(route))continue;
       if(route==='member-add')startAddMember();else go(route);
       if(!$('main').querySelector('.ph'))throw Error(`Missing page heading: ${stage}/${persona}/${route}`);
       audit.push({stage,persona,route});
       $('main').querySelectorAll('p,.cd').forEach(el=>{const t=el.textContent.trim();if(t.length>110)longCopy.add(t);});
     }
   }
   assert(`all available role pages render in ${stage}`,true);
 }
 window.f01PageAudit={visits:audit.length,routes:[...new Set(audit.map(x=>x.route))],stages:Object.keys(STAGES),longCopy:[...longCopy]};
 assert('all 13 routes were covered',window.f01PageAudit.routes.length===13);
 assert('all page content sweep has no removed internal notes',!$('main').textContent.includes('待決定：清空角色後'));
 assert('no runtime errors after prototype-wide sweep',window.f01Errors.length===0);
} catch(e){checks.push({exception:String(e),stack:e.stack});}
$('f01-test-results').textContent=JSON.stringify({checks,errors:window.f01Errors,pageAudit:window.f01PageAudit},null,2);
