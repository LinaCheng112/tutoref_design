"""Apply the explicit F07 follow-up decisions to the imported working source."""
from pathlib import Path

def apply(src, here):
    def rep(a,b):
        nonlocal src
        n=src.count(a)
        if n != 1: raise ValueError(f'Expected one match, got {n}: {a[:100]}')
        src=src.replace(a,b,1)
    rep("const isInit = r => r === '初驗' || r === R2;", "const isRemedial = r => /^初驗補驗(?: \\d+)?$/.test(r);\nconst isInit = r => r === '初驗' || isRemedial(r);")
    rep("const inR2 = l => !!state.remedial?.ids.includes(l.id);", "const remedialRounds = () => state.remedialRounds?.length ? state.remedialRounds : state.remedial ? [state.remedial] : [];\nconst inRound = (l,r) => !!remedialRounds().find(x=>x.round===r)?.ids.includes(l.id);\nconst inR2 = l => remedialRounds().some(x=>x.ids.includes(l.id));")
    rep("const latestInit = l => l && inR2(l) ? R2 : '初驗';", "const latestInit = l => l ? [...remedialRounds()].reverse().find(x=>x.ids.includes(l.id))?.round || '初驗' : '初驗';")
    rep("const roundsOn = () => state.remedial ? ['初驗', R2, '總驗'] : ROUNDS;", "const roundsOn = () => ['初驗', ...remedialRounds().map(x=>x.round), '總驗'];")
    rep("    remedial: null,", "    remedial: null, remedialRounds: [], submissionSnapshots: {}, taskAccess: {},")
    rep("  if (round === R2) return inR2(l) ? 'included' : 'excluded';", "  if (isRemedial(round)) return inRound(l,round) ? 'included' : 'excluded';")
    rep("function frozen(l) { return isSubmitted(l, activeRound()) || (inR2(l) && isSubmitted(l, R2)); }", "function frozen(l) { const r=latestInit(l);return isSubmitted(l,'總驗') || (isRemedial(r) && !state.resultsPublished[r] ? isSubmitted(l,r) : isSubmitted(l,activeRound())); }")
    rep("const isLive = round => round === R2 ? !!state.remedial && !state.resultsPublished[R2] : round === activeRound();", "const isLive = round => isRemedial(round) ? remedialRounds().some(x=>x.round===round) && !state.resultsPublished[round] : round === activeRound();")
    rep("return publishedResult(l, R2) === '補驗' ? '補驗未通過' : '初驗補驗中';", "return publishedResult(l, latestInit(l)) === '補驗' ? '補驗未通過' : '初驗補驗中';")
    rep("const famRound = (f, round) => round === R2 ? familyLessons(f).filter(inR2) : familyLessons(f);", "const famRound = (f, round) => isRemedial(round) ? familyLessons(f).filter(l=>inRound(l,round)) : familyLessons(f);")
    rep("const famRounds = f => state.remedial && familyLessons(f).some(inR2) ? ['初驗', R2, '總驗'] : ROUNDS;", "const famRounds = f => ['初驗', ...remedialRounds().filter(x=>familyLessons(f).some(l=>x.ids.includes(l.id))).map(x=>x.round), '總驗'];")
    rep("const roundOpen = round => round === '初驗' || (round === R2 ? !!state.remedial : !!state.resultsPublished['初驗']);", "const roundOpen = round => round === '初驗' || (isRemedial(round) ? isLive(round) || !!state.resultsPublished[round] : !!state.resultsPublished['初驗']);")
    rep("  const roundOpen = round === '初驗' || (round === R2 ? !!state.remedial : !!state.resultsPublished['初驗']);", "  const roundOpen = round === '初驗' || (isRemedial(round) ? !!remedialRounds().find(x=>x.round===round) : !!state.resultsPublished['初驗']);")
    rep("const versionFor = (l, round) => assignment(round, l.id)?.version || stdCurrent(round).version;", "const versionFor = (l, round) => isRemedial(round) ? assignment('初驗',l.id)?.version || stdCurrent('初驗').version : assignment(round,l.id)?.version || stdCurrent(round).version;")
    rep("const fbKey = (id, round) => (round || latestInit(lessonById(id))) === R2 ? 'r2-' + id : id;", "const fbKey = (id, round) => {const r=round||latestInit(lessonById(id));return isRemedial(r) ? (r===R2?'r2-':r+'-')+id : id;};")
    rep("(round !== R2 || inR2(l))", "(!isRemedial(round) || inRound(l,round))")
    rep("!(round === '初驗' && inR2(l) && isSubmitted(l, R2))", "!remedialRounds().some(x=>x.sources?.[id]===round && isSubmitted(l,x.round))")
    rep("const canCorrect = (round, l) => isInit(round) && !isSubmitted(l, '總驗') && !(round === '初驗' && inR2(l));", "const canCorrect = (round,l) => isInit(round) && !isSubmitted(l,'總驗') && !remedialRounds().some(x=>x.ids.includes(l.id) && x.sources?.[l.id]===round);")
    rep("if (round === '初驗' && inR2(l)) return '已進入初驗補驗';", "if (remedialRounds().some(x=>x.ids.includes(l.id) && x.sources?.[l.id]===round)) return '已進入初驗補驗';")
    rep("    if (round === '初驗') pubBox += remedialBox(unlocked.length + pending.length > 0);", "    if (isInit(round)) pubBox += remedialBox(round);")
    rep("state.remedial = { at: '01/12 09:00', by: '組長阿凱', ids: [3, 8], source: '初驗' };", "state.remedial = { round:R2, at:'01/12 09:00', by:'組長阿凱', ids:[3,8], source:'初驗', sources:{3:'初驗',8:'初驗'} };")
    rep("  if (round === R2) return '';", "  if (isRemedial(round)) return '';")
    rep("round === R2 ? '' : round === '初驗'", "isRemedial(round) ? '' : round === '初驗'")
    # Source-round records and immutable formal snapshots.
    a=src.index('function doSubmitFamily(round, family, by) {');b=src.index('/* M2：每份教案至少',a)
    src=src[:a]+'''function doSubmitFamily(round,family,by) {
  if(state.resultsPublished[round])return 0;
  const prev=submission(round,family), ids=famRound(family,round).filter(l=>willSubmit(l,round)&&!prev?.ids.includes(l.id)).map(l=>l.id);
  if(!ids.length)return 0;
  state.submissionSnapshots ||= {}; state.submissionSnapshots[round] ||= {};
  const snap={at:NOW_SHORT,by:by||parentOf(family),items:ids.map(id=>({id,files:clone(lessonById(id).files),revision:round==='總驗'?clone(revisionOf(id)):null,feedback:clone(feedbackOf(id,round==='總驗'?undefined:isRemedial(round)?remedialRounds().find(x=>x.round===round)?.sources?.[id]:round))}))};
  (state.submissionSnapshots[round][family] ||= []).push(snap);
  if(prev){prev.ids.push(...ids);(prev.added ||= []).push({at:NOW_SHORT,by:snap.by,ids:[...ids]});}
  else state.submissions[round][family]={at:NOW_SHORT,by:snap.by,ids:[...ids]};
  return ids.length;
}
''' +src[b:]
    # Prefer source reviewers; do not rebalance already-published work when new lessons arrive.
    a=src.index('function autoAssign(round, n = 2) {');b=src.index('function reuseInitialAssignment()',a)
    src=src[:a]+'''function autoAssign(round,n=2) {
  const pool=reviewerPool(),load=loadMap(round);let changed=0;
  const order=[...roundLessons(round)].sort((a,b)=>pool.filter(x=>!autoAvoid(a,x)).length-pool.filter(x=>!autoAvoid(b,x)).length||a.id-b.id);
  order.forEach(l=>{
    if(assignment(round,l.id)?.manual || (state.assignPublished[round] && assignedNames(l,round).length))return;
    const before=assignedNames(l,round);let cur=[...before];
    if(!cur.length && (isRemedial(round)||round==='總驗')){
      const source=isRemedial(round)?remedialRounds().find(x=>x.round===round)?.sources?.[l.id]||'初驗':latestInit(l);
      cur=assignedNames(l,source).filter(x=>pool.includes(x)&&!autoAvoid(l,x)).slice(0,n);cur.forEach(x=>load[x]++);
    }
    const need=Math.max(0,n-cur.length);
    const add=pool.filter(x=>!cur.includes(x)&&!autoAvoid(l,x)).sort((x,y)=>load[x]-load[y]||pool.indexOf(x)-pool.indexOf(y)).slice(0,need);
    add.forEach(x=>load[x]++);cur.push(...add);
    if(cur.join()!==before.join()){state.assign[round][l.id]={reviewers:cur,version:versionFor(l,round)};changed++;}
  });
  if(!state.assignPublished[round])balanceAssign(round);return changed;
}
''' +src[b:]
    src=src.replace("version: assignment(round, id)?.version || stdCurrent(round).version", "version: versionFor(l,round)")
    src=src.replace("version: assignment(round, l.id)?.version || stdCurrent(round).version", "version: versionFor(l,round)")
    # Scope all formal notifications to the actual task/result participants.
    rep("const audience = { roles: ['驗收者'], families: [] };", "const audience = {roles:[],families:[],members:uniq(roundLessons(round).flatMap(l=>assignedNames(l,round)))};")
    rep("const annId = state.nextAnnouncementId, audience = { roles: ['撰寫者', '家長'], families: round === R2 ? uniq(roundLessons(R2).map(l => l.family)) : [] };", "const annId=state.nextAnnouncementId,audience={roles:[],families:[],members:f07ResultRecipients(round)};")
    rep("state.assignPublished[round] = true; state.publishedAt[round] = NOW_SHORT;", "state.assignPublished[round] = true; state.publishedAt[round] = NOW_SHORT; f07ReleaseAssignments(round,null,false);")
    rep("function annRecipients() { return state.members.filter(m => !m.left && activeIds(m).some(i => (!ann.roles.length || ann.roles.some(r => i.roles.includes(r))) && (!ann.families.length || ann.families.includes(i.family)))); }", "function annRecipients(){const target=f07EditorRecipients();return target?state.members.filter(m=>!m.left&&target.includes(m.name)):state.members.filter(m=>!m.left&&activeIds(m).some(i=>(!ann.roles.length||ann.roles.some(r=>i.roles.includes(r)))&&(!ann.families.length||ann.families.includes(i.family))));}")
    # Keep the existing recipient preview, omit scope-widening pills for formal publication.
    a=src.index('    <span class="flabel">公告對象</span><div class="pills"');b=src.index('<div class="small muted" style="background:var(--b100)',a)
    block=src[a:b];src=src[:a]+"    <span class=\"flabel\">公告對象</span>${f07EditorRecipients() ? '' : `"+block.split('</span>',1)[1]+"`}"+src[b:]
    rep("audience: { roles: [...ann.roles], families: [...ann.families] }, action, delivery:", "audience: f07EditorRecipients()?{roles:[],families:[],members:f07EditorRecipients()}:{roles:[...ann.roles],families:[...ann.families]}, action, delivery:")
    rep("if (openingTasks) { state.assignSaved[ann.round] = true; state.assignPublished[ann.round] = true; state.publishedAt[ann.round] = NOW_SHORT; }", "if(openingTasks){state.assignSaved[ann.round]=true;state.assignPublished[ann.round]=true;state.publishedAt[ann.round]=NOW_SHORT;f07ReleaseAssignments(ann.round,null,false);}")
    # Save newly assigned tasks before exposing them to reviewers.
    rep("state.assignSaved[round] = true; state.assignSkipped = null; ui.selAssign.clear(); renderMain();", "state.assignSaved[round] = true; state.assignSkipped = null; ui.selAssign.clear(); if(state.assignPublished[round])f07ReleaseAssignments(round);renderMain();")
    rep("    closeModal(); renderMain();\n    const w = assignWarns(l, next);", "    if(state.assignPublished[round])f07ReleaseAssignments(round,[id]);\n    closeModal(); renderMain();\n    const w = assignWarns(l, next);")
    a=src.index('ROUTES.tasks = function () {');b=src.index('function openAuthorLesson(',a)
    block=src[a:b].replace("assignedNames(l, round).includes(m.name)", "f07ReleasedNames(l,round).includes(m.name)");src=src[:a]+block+src[b:]
    rep("!assignedNames(l, round).includes(me().name)", "!f07ReleasedNames(l,round).includes(me().name)")
    # Cut-term keeps archived state through the existing snapshot and clears new round maps.
    rep("state.scope = { 初驗: {}, 總驗: {} };", "state.remedial=null;state.remedialRounds=[];state.submissionSnapshots={};state.taskAccess={};state.resultLog={初驗:[],總驗:[]};state.publications={初驗:[],總驗:[]};\n  state.scope = { 初驗: {}, 總驗: {} };")
    rep("resReady = arr.length && arr.every(l => resultOf(round, l.id).confirmed) && !state.resultsPublished[round]", "resReady = f07FormalResultReady(round)")
    rep("function publishAnn() {", "function publishAnn() {\n  if(!isManager())return;\n  if(ann.openResults&&!state.resultsPublished[ann.round]&&!f07FormalResultReady(ann.round)){renderAnnEditor();return;}")
    # Source lesson views use the relevant formal snapshot, not a mutable latest draft.
    # Preserve source reviewers and existing published tasks during balancing.
    rep("const movable = (round, l, name) => !assignment(round, l.id)?.manual", "const movable = (round, l, name) => !state.taskAccess?.[round]?.[l.id]?.length && !(assignment(round,l.id)?.reused||[]).includes(name) && !assignment(round, l.id)?.manual")
    rep("state.assign[round][l.id]={reviewers:cur,version:versionFor(l,round)}", "state.assign[round][l.id]={reviewers:cur,version:versionFor(l,round),reused:isRemedial(round)?cur.filter(n=>assignedNames(l,remedialRounds().find(x=>x.round===round)?.sources?.[l.id]||'初驗').includes(n)):[]}")
    rep("state.announcements = []; state.bannerDismissed = {}; state.assignSkipped = null;", "state.announcements = []; state.bannerDismissed = {}; state.assignSkipped = null; state.remedial=null;state.remedialRounds=[];state.submissionSnapshots={};state.taskAccess={};state.resultLog={初驗:[],總驗:[]};state.publications={初驗:[],總驗:[]};")
    rep("const r = revisionOf(l.id), sub1 = submission('初驗', l.family);", "const r = f07SnapshotFor(l.id,'總驗')?.revision || revisionOf(l.id), sub1 = submission('初驗', l.family);")
    rep("dis = readonly ? 'disabled' : '', fb = feedbackOf(l.id).filter(f => !f.comment);", "dis = readonly ? 'disabled' : '', fb = (f07SnapshotFor(l.id,'總驗')?.feedback || feedbackOf(l.id)).filter(f => !f.comment);")
    # An existing lesson's open remedial draft is independent of final deadlines.
    rep("!f01Check(null, 'submit')) return;", "!f01Check(null, 'submit',l?f07EditRound(l):activeRound())) return;")
    rep("f01Base.openUpload(opts); up.f01Context = f01Context();", "f01Base.openUpload(opts); if(up){up.f01Context=f01Context();up.f07Round=l?f07EditRound(l):activeRound();}")
    rep("up?.data.term === state.term ? 'submit' : null)) return;", "up?.data.term === state.term ? 'submit' : null,up?.f07Round)) return;")
    rep("lessonById(up.id)?.term === state.term ? 'submit' : null)) return;", "lessonById(up.id)?.term === state.term ? 'submit' : null,up?.f07Round)) return;")
    rep("function autoFill(round) { const n = autoAssign(round, ui.autoN), sp = loadSpread(round); renderMain(); toast(`", "function autoFill(round) { const n = autoAssign(round, ui.autoN), sp = loadSpread(round); renderMain(); if(state.assignPublished[round]){toast(`已自動分配 ${n} 份`);return;} toast(`")
    rep("if (aud.members?.length) return aud.members.includes(m.name);", "if(Array.isArray(aud.members))return aud.members.includes(m.name);")
    rep("allLocked = locked === arr.length;", "allLocked = locked === arr.length && (pub || f07FormalResultReady(round));")
    rep("toast(`${round}分配已儲存，可以發布驗收任務`)", "toast(state.assignPublished[round]?`${round}分配已儲存`:`${round}分配已儲存，可以發布驗收任務`)")
    rep("if (aud.members?.length) return [...aud.members];", "if(Array.isArray(aud.members))return [...aud.members];")
    rep("if (a.audience?.members?.length) return `指定成員：${a.audience.members.join('、')}`;", "if(Array.isArray(a.audience?.members))return `指定成員：${a.audience.members.join('、')||'0 位'}`;")
    # New helpers are function declarations so seed construction can initialize access maps.
    anchor='f01DemoReset();\nconst f07Fixture ='
    rep(anchor,(here/'decisions.js').read_text()+'\n'+anchor)
    return src
