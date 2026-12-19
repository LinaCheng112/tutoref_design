(async()=>{
const checks=[];const check=(name,ok)=>{checks.push({name,result:ok?'Pass':'Fail'});if(!ok)throw Error(name);};const tick=()=>new Promise(r=>setTimeout(r,0));
try{
check('nine linked role handoff steps exist',Array.from({length:9},(_,i)=>document.getElementById('step-'+(i+1))).every(Boolean)&&document.querySelectorAll('#workflow-diagram svg a').length===9);
const filter=document.getElementById('role-filter');
for(const [role,expected] of [['ux',['step-1','step-2','step-3','step-4']],['lead',['step-5','step-8']],['dev',['step-6','step-7','step-9']]]){
 filter.value=role;filter.dispatchEvent(new Event('change'));const selected=[...document.querySelectorAll('details.selected')].map(n=>n.id);
 check(role+' sees owned steps and other handoffs remain visible',JSON.stringify(selected)===JSON.stringify(expected)&&document.querySelectorAll('details[data-owner]:not([hidden])').length===9);
}
filter.value='all';filter.dispatchEvent(new Event('change'));check('all role view resets highlighting',!document.querySelector('details.selected'));
document.querySelector('#workflow-diagram a[href="#step-7"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));location.hash='#step-7';window.dispatchEvent(new Event('hashchange'));await tick();
check('flow selection opens matching instructions',document.getElementById('step-7').open&&document.querySelector('.flow-nodes [aria-current="location"]')?.hash==='#step-7');
const example=document.querySelector('#f01-example details');check('real F01 example is initially collapsed',!example.open);example.querySelector('summary').click();check('example can expand',example.open);example.querySelector('summary').click();check('example can collapse',!example.open);
const buttons=[...document.querySelectorAll('[data-copy]')];check('all nine role prompts are available',buttons.length===9&&buttons.every(b=>document.getElementById(b.dataset.copy)));
document.getElementById('step-1').open=true;let copied='';Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async v=>{copied=v;}}});buttons[0].click();await tick();check('copy prompt works without touching real clipboard',copied===document.getElementById('prompt-1').textContent&&copied.includes('＿＿＿＿')&&buttons[0].textContent==='已複製');
document.getElementById('step-2').open=true;Object.defineProperty(navigator,'clipboard',{configurable:true,value:undefined});document.execCommand=()=>false;buttons[1].click();await tick();check('clipboard denial selects complete prompt for manual copy',buttons[1].textContent==='已選取文字'&&getSelection().toString()===document.getElementById('prompt-2').textContent);
const panel=document.getElementById('wiki-panel'),frame=document.getElementById('wiki-frame');check('wiki starts unloaded in same hub',!panel.open&&!frame.getAttribute('src'));
document.querySelector('[data-wiki="error-prevention"]').click();await tick();check('step keyword opens embedded wiki at correct anchor',panel.open&&frame.getAttribute('src')==='docs/ui/uiux-wiki.html#error-prevention');
check('current prototype is a direct actionable link',document.getElementById('open-current').getAttribute('href')==='prototype/working/F01-cycle-management-v1/prototype.html'&&document.getElementById('open-current').target==='_blank');
check('implementation rework and rule return paths are explicit',document.querySelector('.return-list a[href="#step-6"]')&&document.querySelector('.return-list a[href="#step-2"]'));
check('no hub runtime errors',window.guideErrors.length===0);
}catch(e){checks.push({exception:String(e),stack:e.stack});}
const p=document.createElement('pre');p.id='guide-test-results';p.textContent=JSON.stringify({checks,errors:window.guideErrors},null,2);document.body.append(p);
})();
