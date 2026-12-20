/* Explicit follow-up decisions: generic remedial rounds, immutable submissions,
   exact recipients and saved-task access. All data here is local fixture data. */
function f07ResultRecipients(round) {
  return correctionRecipients(roundLessons(round));
}
function f07EditorRecipients() {
  if(!ann)return null;
  if(ann.key==='result'||ann.openResults)return f07ResultRecipients(ann.round);
  if(ann.key==='schedule'||ann.openTasks)return uniq(roundLessons(ann.round).flatMap(l=>assignedNames(l,ann.round)));
  return null;
}
function f07ReleasedNames(l,round) {
  if(!state.assignPublished[round])return [];
  return state.taskAccess?.[round]?.[l.id] || [];
}
function f07ReleaseAssignments(round,ids=null,notify=true) {
  state.taskAccess ||= {};const access=state.taskAccess[round] ||= {}, added=[];
  (ids||roundLessons(round).map(l=>l.id)).forEach(id=>{
    const l=lessonById(id),next=assignedNames(l,round),prev=access[id]||[];
    next.filter(n=>!prev.includes(n)).forEach(n=>added.push(n));access[id]=[...next];
  });
  const names=uniq(added);if(notify&&names.length){
    const [title,body]=annText('schedule',round);
    pushAnnouncement({title,body,audience:{roles:[],families:[],members:names},action:{type:'review',round},delivery:makeDelivery(names)});
  }
}
function f07FormalResultReady(round) {
  const pending=remedialRounds().find(x=>x.round===round)?.ids||[];
  if(pending.some(id=>!isSubmitted(lessonById(id),round)))return false;
  const arr=roundLessons(round);return arr.length>0&&arr.every(l=>resultOf(round,l.id).confirmed)&&!state.resultsPublished[round];
}
function f07NewRound() {
  const rounds=[...remedialRounds()],r={round:rounds.length?R2+' '+(rounds.length+1):R2,ids:[],sources:{},at:stamp(),by:me().name};
  state.remedialRounds=rounds;state.remedialRounds.push(r);state.remedial=r;
  for(const key of ['scope','submissions','assign','records','results','taskAccess'])state[key][r.round]={};
  state.resultLog[r.round]=[];state.publications[r.round]=[];
  for(const key of ['assignSaved','assignPublished','resultsPublished'])state[key][r.round]=false;
  return r;
}
function f07TargetRound(){return [...remedialRounds()].reverse().find(r=>!state.resultsPublished[r.round]);}
function f07SnapshotFor(id,round){
  const l=lessonById(id);return (state.submissionSnapshots?.[round]?.[l.family]||[]).flatMap(x=>x.items).find(x=>x.id===id)||null;
}
/* Retry outcomes are injected only by tests; a failed recipient remains retryable. */
retryDelivery=function(id){
  if(!isManager())return;const a=state.announcements.find(x=>x.id===id),d=a?.delivery;if(!d?.failed.length)return;
  const attempted=d.failed.map(x=>x.name),fail=new Set(state.deliveryRetryFailures||[]);
  const succeeded=attempted.filter(n=>!fail.has(n));
  d.sent=uniq([...d.sent,...succeeded]);d.failed=d.failed.filter(x=>fail.has(x.name));
  d.retried.push({at:stamp(),by:me().name,names:attempted,succeeded,failed:d.failed.map(x=>x.name)});render();
};
const f07DocPreview=docPreview;
docPreview=function(l,round){const snap=f07SnapshotFor(l.id,round);return f07DocPreview(snap?{...l,files:clone(snap.files)}:l,round);};

function f07EditRound(l){const r=latestInit(l);return isRemedial(r)&&!state.resultsPublished[r]&&!isSubmitted(l,r)?r:'總驗';}
setFb=function(id,fid,value,round='初驗'){if(f01Check(f01ModalContext,'submit',f07EditRound(lessonById(id))))return f01Base.setFb(id,fid,value,round);};
setFbReason=function(id,fid,value,round='初驗'){if(f01Check(f01ModalContext,'submit',f07EditRound(lessonById(id))))return f01Base.setFbReason(id,fid,value,round);};
