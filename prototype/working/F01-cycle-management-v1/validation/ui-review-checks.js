
try {
 f01DemoReset();const trigger=[...$('main').querySelectorAll('button')].find(b=>b.textContent==='開始新的一期');trigger.focus();trigger.click();
 assert('dialog announces its name and starts before confirmation input',document.activeElement===$('f01DialogTitle') && $('modalBox').getAttribute('aria-labelledby')==='f01DialogTitle');
 const cancel=[...$('modalBox').querySelectorAll('button')].find(b=>b.textContent==='取消');cancel.focus();document.dispatchEvent(new KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));
 assert('tab remains inside opening dialog',document.activeElement===$('modalBox').querySelector('button'));
 closeModal();assert('cancel restores focus to opening control',document.activeElement===trigger);
 start();f01LoadMembers();role('leader');go('settings');
 assert('schedule is grouped into initial and final rounds',$('f01ScheduleCard').querySelectorAll('fieldset').length===2);
 $('f01_initialSubmit').value='2027-02-01T23:59';$('f01_initialSubmit').dispatchEvent(new Event('input'));
 assert('draft progress distinguishes unsaved data and missing dates',$('f01ScheduleProgress').textContent.includes('已填 1/4') && $('f01ScheduleProgress').textContent.includes('尚未儲存') && $('f01ScheduleProgress').textContent.includes('總驗驗收截止'));
 f01DemoDates();$('f01_initialReview').value='2027-01-01T23:59';f01SaveSchedule();
 assert('invalid date identifies and focuses the field',$('f01_initialReview').getAttribute('aria-invalid')==='true' && document.activeElement===$('f01_initialReview') && $('f01ScheduleError').textContent.includes('初驗驗收截止'));
 assert('coaching is clearly distinct from product UI',$('f01Coach').textContent.includes('不屬於正式產品') && $('f01Coach').textContent.includes('幫我觀察'));
 assert('no runtime errors after UI review',window.f01Errors.length===0);
} catch(e) {checks.push({exception:String(e),stack:e.stack});}
$('f01-test-results').textContent=JSON.stringify({checks,errors:window.f01Errors},null,2);
