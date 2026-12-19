(async()=>{
const tests=[];const check=(name,ok)=>{tests.push({name,result:ok?'Pass':'Fail'});if(!ok)throw Error(name);};
try{
check('seven workflow steps are available',Array.from({length:7},(_,i)=>document.getElementById('phase-'+(i+1))).every(Boolean));
const example=document.querySelector('#f01-example details');check('F01 real example is collapsed by default',example && !example.open);example.querySelector('summary').click();check('real example expands',example.open);example.querySelector('summary').click();check('real example collapses',!example.open);
location.hash='#phase-3';window.dispatchEvent(new Event('hashchange'));check('flow highlights current step',document.querySelector('.flow-nodes a[aria-current="location"]')?.hash==='#phase-3');
const buttons=[...document.querySelectorAll('button[data-copy]')];check('every copy control has a prompt',buttons.length>7 && buttons.every(b=>document.getElementById(b.dataset.copy)));
check('generic opening keeps variable input blank',document.getElementById(buttons[0].dataset.copy).textContent.includes('＿＿＿＿'));
let copied='';Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async v=>{copied=v;}}});buttons[0].click();await new Promise(r=>setTimeout(r,0));check('copy button uses its complete prompt',copied===document.getElementById(buttons[0].dataset.copy).textContent && buttons[0].textContent==='已複製');
Object.defineProperty(navigator,'clipboard',{configurable:true,value:undefined});document.execCommand=()=>false;for(let p=buttons[1].parentElement;p;p=p.parentElement){if(p.tagName==='DETAILS')p.open=true;}buttons[1].click();await new Promise(r=>setTimeout(r,0));check('blocked clipboard offers selected text fallback',buttons[1].textContent==='已選取文字' && window.getSelection().toString()===document.getElementById(buttons[1].dataset.copy).textContent);
check('principle wiki and working prototype are linked',!!document.querySelector('a[href="../ui/uiux-wiki.html"]') && !!document.querySelector('a[href="../../prototype/working/F01-cycle-management-v1/prototype.html"]'));
check('no page runtime errors',window.guideErrors.length===0);
}catch(e){tests.push({exception:String(e)});}
const p=document.createElement('pre');p.id='guide-test-results';p.textContent=JSON.stringify({checks:tests,errors:window.guideErrors},null,2);document.body.append(p);
})();
