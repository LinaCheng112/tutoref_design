"""Rebuild the accepted F07 working from the pinned F01 baseline.

Usage: python3 -I prototype/working/F07-initial-result-remedial-v1/build.py
The accepted master may advance. Never apply the same patch on top of a newer master.
"""
from pathlib import Path
import hashlib

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'F01-cycle-management-v1' / 'prototype.html'
base_bytes = BASE.read_bytes()
if hashlib.sha256(base_bytes).hexdigest() != '433d8b558da7c5fda91ec8a1cd6cbfca289b937fd4e67307c41c6616b18b999f':
    raise SystemExit('Pinned F01 baseline changed; restore or explicitly migrate the build baseline')
src = base_bytes.decode('utf-8')
src = src.replace('<title>Tutoref F01｜開期流程工作副本</title>', '<title>Tutoref Prototype Master｜2026-12-20</title>', 1)
if hashlib.sha256(src.encode('utf-8')).hexdigest() != '75bfa1a311aa40d67e212f967c9c788fd5455597639a50b0ef8993b122d5f244':
    raise SystemExit('Pinned baseline is not the accepted pre-F07 master')
path = HERE / 'prototype.html'


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        raise SystemExit(f'expected {count} match(es), found {n}:\n{old[:160]}')
    src = src.replace(old, new)


rep("<title>Tutoref Prototype Master｜2026-12-20</title>", "<title>Tutoref F07 Working｜初驗結果與補驗</title>")

# ---------------------------------------------------------------- constants
rep("const ROUNDS = ['初驗', '總驗'];",
    "const ROUNDS = ['初驗', '總驗'];\n"
    "/* F07（M3）：初驗補驗是新的一輪初驗，沿用初驗送件、分配、驗收與結果發布；第 1 輪資料不變 */\n"
    "const R2 = '初驗補驗';\n"
    "const isInit = r => r === '初驗' || r === R2;\n"
    "const inR2 = l => !!state.remedial?.ids.includes(l.id);\n"
    "const latestInit = l => l && inR2(l) ? R2 : '初驗';\n"
    "const roundsOn = () => state.remedial ? ['初驗', R2, '總驗'] : ROUNDS;\n"
    "/* 示範用：這兩位的 Email 會寄送失敗，用來試「查詢失敗與重試」 */\n"
    "const DEMO_BOUNCE = { 高子涵: '收件信箱已滿，對方伺服器退回', 黃柏翰: '找不到這個 Email 地址' };")

# ---------------------------------------------------------------- state
rep("    scope: { 初驗: {}, 總驗: {} },\n    submissions: { 初驗: {}, 總驗: {} },",
    "    scope: { 初驗: {}, 總驗: {}, 初驗補驗: {} },\n    submissions: { 初驗: {}, 總驗: {}, 初驗補驗: {} },")
rep("    assign: { 初驗: {}, 總驗: {} },\n    assignSaved: { 初驗: false, 總驗: false },\n    assignPublished: { 初驗: false, 總驗: false },",
    "    assign: { 初驗: {}, 總驗: {}, 初驗補驗: {} },\n    assignSaved: { 初驗: false, 總驗: false, 初驗補驗: false },\n    assignPublished: { 初驗: false, 總驗: false, 初驗補驗: false },")
rep("    records: { 初驗: {}, 總驗: {} },\n    results: { 初驗: {}, 總驗: {} },\n    resultsPublished: { 初驗: false, 總驗: false },",
    "    records: { 初驗: {}, 總驗: {}, 初驗補驗: {} },\n    results: { 初驗: {}, 總驗: {}, 初驗補驗: {} },\n    resultsPublished: { 初驗: false, 總驗: false, 初驗補驗: false },\n"
    "    resultLog: { 初驗: [], 總驗: [], 初驗補驗: [] },\n    publications: { 初驗: [], 總驗: [], 初驗補驗: [] },\n    remedial: null,")

# ---------------------------------------------------------------- scope / round helpers
rep("  if (round === '總驗') return scopeOf(l, '初驗');\n  return l.note ? 'excluded' : 'included';",
    "  if (round === '總驗') return scopeOf(l, '初驗');\n  if (round === R2) return inR2(l) ? 'included' : 'excluded';\n  return l.note ? 'excluded' : 'included';")
rep("function frozen(l) { return isSubmitted(l, activeRound()); }",
    "function frozen(l) { return isSubmitted(l, activeRound()) || (inR2(l) && isSubmitted(l, R2)); }\n"
    "/* 初驗補驗與總驗可同時進行：補驗輪開啟後、公告前都算進行中 */\n"
    "const isLive = round => round === R2 ? !!state.remedial && !state.resultsPublished[R2] : round === activeRound();\n"
    "/* 進總驗的資格：最後一輪初驗（第 1 輪或補驗輪）公告為「通過」 */\n"
    "const finalEligible = l => isSubmitted(l, '初驗') && publishedResult(l, latestInit(l)) === '通過';\n"
    "function finalGate(l) {\n"
    "  if (!isSubmitted(l, '初驗') || finalEligible(l) || !state.resultsPublished['初驗']) return '';\n"
    "  if (!inR2(l)) return publishedResult(l, '初驗') === '補驗' ? '待初驗補驗' : '';\n"
    "  return publishedResult(l, R2) === '補驗' ? '補驗未通過' : '初驗補驗中';\n"
    "}\n"
    "const famRound = (f, round) => round === R2 ? familyLessons(f).filter(inR2) : familyLessons(f);\n"
    "const famRounds = f => state.remedial && familyLessons(f).some(inR2) ? ['初驗', R2, '總驗'] : ROUNDS;")
rep("const willSubmit = (l, round) => scopeOf(l, round) === 'included' && !notInReview(l);",
    "const willSubmit = (l, round) => scopeOf(l, round) === 'included' && !notInReview(l) && (round !== '總驗' || finalEligible(l));")

# standards: 補驗輪用初驗標準
rep("const stdCurrent = round => { const v = state.standards[round].versions; return v[v.length - 1]; };\nconst stdVersion = (round, n) => state.standards[round].versions.find(v => v.version === n) || stdCurrent(round);",
    "const stdCurrent = round => { const v = state.standards[isInit(round) ? '初驗' : round].versions; return v[v.length - 1]; };\nconst stdVersion = (round, n) => state.standards[isInit(round) ? '初驗' : round].versions.find(v => v.version === n) || stdCurrent(round);")

rep("const roundOpen = round => round === '初驗' || !!state.resultsPublished['初驗'];",
    "const roundOpen = round => round === '初驗' || (round === R2 ? !!state.remedial : !!state.resultsPublished['初驗']);")

# results: 撰寫者／家長只看到「已公告的值」，更正公告前維持原結果
rep("const publishedResult = (l, round) => state.resultsPublished[round] && resultOf(round, l.id).confirmed ? resultOf(round, l.id).value : '';",
    "const publishedResult = (l, round) => state.resultsPublished[round] ? (resultOf(round, l.id).publicValue || '') : '';\n"
    "function setResultValue(round, id, v) { if (!isManager()) return; const r = state.results[round][id] || {}; state.results[round][id] = { ...r, value: v, confirmed: false, stale: false }; }")
rep("function avgInitial(l) { const v = assignedNames(l, '初驗').map(n => recordOf('初驗', l.id, n)?.score)",
    "function avgInitial(l, round = '初驗') { const v = assignedNames(l, round).map(n => recordOf(round, l.id, n)?.score)")
rep("const feedbackOf = id => state.feedback[id] || [];\nfunction feedbackSource(l, item) { const i = assignedNames(l, '初驗').indexOf(item.reviewer);",
    "/* 每一輪初驗的回饋分開保存；未指定輪次時取這份教案最後一輪初驗的回饋（總驗使用） */\n"
    "const fbKey = (id, round) => (round || latestInit(lessonById(id))) === R2 ? 'r2-' + id : id;\n"
    "const feedbackOf = (id, round) => state.feedback[fbKey(id, round)] || [];\n"
    "function feedbackSource(l, item, round) { round = round || latestInit(l); const i = assignedNames(l, round).indexOf(item.reviewer);")
rep("function feedbackFromDraft(l, name, draft) {\n  const std = stdVersion('初驗', versionFor(l, '初驗'));",
    "function feedbackFromDraft(l, name, draft, round = '初驗') {\n  const std = stdVersion(round, versionFor(l, round));")
rep("  state.feedback[l.id] = [...feedbackOf(l.id).filter(x => x.reviewer !== name), ...items];",
    "  state.feedback[fbKey(l.id, round)] = [...feedbackOf(l.id, round).filter(x => x.reviewer !== name), ...items];")

# ---------------------------------------------------------------- announcements: members audience + delivery
rep("  const aud = a.audience || { roles: [], families: [] }, m = me();\n",
    "  const aud = a.audience || { roles: [], families: [] }, m = me();\n  if (aud.members?.length) return aud.members.includes(m.name);\n")
rep("function audienceLabel(a) { const r = a.audience?.roles || []",
    "function audienceLabel(a) { if (a.audience?.members?.length) return `指定成員：${a.audience.members.join('、')}`; const r = a.audience?.roles || []")
rep("function pushAnnouncement(a) {",
    "function audienceMembers(aud) { aud = aud || { roles: [], families: [] }; if (aud.members?.length) return [...aud.members]; return state.members.filter(m => !m.left && activeIds(m).some(i => (!aud.roles.length || aud.roles.some(r => i.roles.includes(r))) && (!aud.families.length || aud.families.includes(i.family)))).map(m => m.name); }\n"
    "function makeDelivery(names) { return { at: NOW_SHORT, sent: names.filter(n => !DEMO_BOUNCE[n]), failed: names.filter(n => DEMO_BOUNCE[n]).map(n => ({ name: n, email: memberByName(n)?.email || '', reason: DEMO_BOUNCE[n] })), retried: [] }; }\n"
    "/* M3-T6：管理者查看寄送失敗並重試；只重寄失敗的人 */\n"
    "function retryDelivery(id) { if (!isManager()) return; const a = state.announcements.find(x => x.id === id), d = a?.delivery; if (!d || !d.failed.length) return; const names = d.failed.map(f => f.name); d.retried.push({ at: stamp(), by: me().name, names }); d.sent.push(...names); d.failed = []; render(); toast(`已重新寄送給 ${names.length} 位`); }\n"
    "function deliveryHtml(a) {\n"
    "  const d = a.delivery; if (!d || !isManager()) return '';\n"
    "  return `<div class=\"banner ${d.failed.length ? 'alert' : 'done'}\" style=\"margin:12px 0 0\"><div class=\"row between\" style=\"align-items:center\"><b>Email 寄送：成功 ${d.sent.length} 位・失敗 ${d.failed.length} 位</b>${d.failed.length ? `<button class=\"btn sm primary\" onclick=\"retryDelivery(${a.id})\">重試失敗的 ${d.failed.length} 位</button>` : ''}</div>${d.failed.length ? `<ul style=\"margin:6px 0 0\">${d.failed.map(f => `<li><span style=\"font-weight:700\">${esc(f.name)}</span>・${esc(f.email)}：${esc(f.reason)}</li>`).join('')}</ul><p>已成功的不會重寄。</p>` : ''}${d.retried.length ? `<p>已重試：${d.retried.map(r => `${r.at}（${r.names.length} 位）`).join('、')}</p>` : ''}</div>`;\n"
    "}\n"
    "function openAnnFromPub(id) { ui.annExpanded.add(id); go('ann'); }\n"
    "function pushAnnouncement(a) {")

# ---------------------------------------------------------------- domain actions
rep("""function doSubmitFamily(round, family, by) {
  const ids = familyLessons(family).filter(l => willSubmit(l, round)).map(l => l.id);
  state.submissions[round][family] = { at: NOW_SHORT, by: by || parentOf(family), ids };
  return ids.length;
}""", """function doSubmitFamily(round, family, by) {
  const prev = state.submissions[round][family], ids = famRound(family, round).filter(l => willSubmit(l, round) && !prev?.ids.includes(l.id)).map(l => l.id);
  /* 已送出的家別之後補送（例如初驗補驗通過後補送總驗）：附加到原送件，保留補送紀錄 */
  if (prev) { prev.ids.push(...ids); (prev.added = prev.added || []).push({ at: NOW_SHORT, by: by || parentOf(family), ids }); return ids.length; }
  state.submissions[round][family] = { at: NOW_SHORT, by: by || parentOf(family), ids };
  return ids.length;
}""")
rep("""function completeReview(round, l, name, k = 0) {
  if (round === '初驗') {
    const draft = simulatedInitialDraft(l, name, k), std = stdVersion('初驗', versionFor(l, '初驗')), score = scoreOf(draft.checked, std);
    upsertRecord('初驗', l.id, name, { draft, score, band: bandOf(score, std.scoring)[0], submitted: true, submittedAt: NOW_SHORT });
    feedbackFromDraft(l, name, draft);""", """function completeReview(round, l, name, k = 0) {
  if (isInit(round)) {
    const draft = simulatedInitialDraft(l, name, k), std = stdVersion(round, versionFor(l, round)), score = scoreOf(draft.checked, std);
    upsertRecord(round, l.id, name, { draft, score, band: bandOf(score, std.scoring)[0], submitted: true, submittedAt: NOW_SHORT });
    feedbackFromDraft(l, name, draft, round);""")
rep("  if (round === '初驗') upsertRecord('初驗', l.id, name, { draft: simulatedInitialDraft(l, name, k), draftSavedAt: NOW_SHORT });",
    "  if (isInit(round)) upsertRecord(round, l.id, name, { draft: simulatedInitialDraft(l, name, k), draftSavedAt: NOW_SHORT });")


rep("""function publishTasks(round, by = '組長阿凱') {
  state.assignSaved[round] = true; state.assignPublished[round] = true; state.publishedAt[round] = NOW_SHORT;
  state.announcements.unshift({ id: state.nextAnnouncementId++, title: `27 冬${round}開始：驗收任務已開放`, date: NOW.slice(0, 10), body: `${round}驗收分配已完成，驗收者請到「我的驗收任務」查看被分配的教案。`, audience: { roles: ['驗收者'], families: [] }, action: { type: 'review', round }, readBy: [by] });
}
function publishResults(round, by = '組長阿凱') {
  state.resultsPublished[round] = true; state.publishedAt[round + '結果'] = NOW_SHORT;
  state.announcements.unshift({ id: state.nextAnnouncementId++, title: `27 冬${round}結果公告`, date: NOW.slice(0, 10), body: `${round}結果已確認，撰寫者請到「我的驗收任務」查看回饋；家長可在「家內教案」查看本家結果。`, audience: { roles: ['撰寫者', '家長'], families: [] }, action: { type: 'result', round }, readBy: [by] });
}""", """function publishTasks(round, by = '組長阿凱') {
  state.assignSaved[round] = true; state.assignPublished[round] = true; state.publishedAt[round] = NOW_SHORT;
  const audience = { roles: ['驗收者'], families: [] };
  state.announcements.unshift({ id: state.nextAnnouncementId++, title: `27 冬${round}開始：驗收任務已開放`, date: NOW.slice(0, 10), body: `${round}驗收分配已完成，驗收者請到「我的驗收任務」查看被分配的教案。`, audience, action: { type: 'review', round }, readBy: [by], delivery: makeDelivery(audienceMembers(audience)) });
}
function publishResults(round, by = '組長阿凱') {
  state.resultsPublished[round] = true; state.publishedAt[round + '結果'] = NOW_SHORT;
  const annId = state.nextAnnouncementId, audience = { roles: ['撰寫者', '家長'], families: round === R2 ? uniq(roundLessons(R2).map(l => l.family)) : [] };
  state.announcements.unshift({ id: state.nextAnnouncementId++, title: `27 冬${round}結果公告`, date: NOW.slice(0, 10), body: `${round}結果已確認，撰寫者請到「我的驗收任務」查看回饋；家長可在「家內教案」查看本家結果。`, audience, action: { type: 'result', round }, readBy: [by], delivery: makeDelivery(audienceMembers(audience)) });
  recordFirstPublication(round, by, annId);
}
/* M3：發布紀錄與公告同時建立；首次發布時記下每份教案公開的結果 */
function recordFirstPublication(round, by, annId) {
  const arr = roundLessons(round).filter(l => resultOf(round, l.id).confirmed);
  arr.forEach(l => { state.results[round][l.id].publicValue = resultOf(round, l.id).value; });
  state.publications[round].push({ kind: '首次發布', at: NOW_SHORT, by, annId, count: arr.length });
}""")

# ---------------------------------------------------------------- stage builder: 示範補驗輪
rep("    demoRevision(11, ['plan', 'slides']); demoRevision(8, ['plan', 'slides']); demoRevision(9, ['plan', 'slides', 'ws']); demoRevision(10, ['plan', 'slides']);",
    "    demoRevision(11, ['plan', 'slides']); demoRevision(9, ['plan', 'slides', 'ws']); demoRevision(10, ['plan', 'slides']);")
rep("""  if (at('final')) {
    setClock('01/14 19:00');
    demoRevision(3, ['plan', 'slides', 'ws'], '補驗：重寫課程目標與評量方式。'); demoRevision(15, ['plan', 'slides', 'ws']); demoRevision(1, ['plan', 'slides']);
    roundLessons('初驗').filter(l => l.family !== '利稻' && !revisionOf(l.id)).forEach""",
    """  if (at('final')) {
    /* 初驗補驗與總驗同時進行：01/12 開補驗輪，電光、利稻各一份 */
    setClock('01/12 09:00'); state.remedial = { at: '01/12 09:00', by: '組長阿凱', ids: [3, 8], source: '初驗' };
    setClock('01/13 10:00'); doSubmitFamily(R2, '電光', '電光家長'); doSubmitFamily(R2, '利稻', '林小明');
    setClock('01/13 12:00'); autoAssign(R2, 2); publishTasks(R2);
    setClock('01/14 19:00');
    demoRevision(15, ['plan', 'slides', 'ws']); demoRevision(1, ['plan', 'slides']);
    roundLessons('初驗').filter(l => l.family !== '利稻' && !revisionOf(l.id) && finalEligible(l)).forEach""")
rep("""    setClock('01/16 21:00');
    const hold = { 驗收者一: ['draft'], 陳怡君: ['none'], 林小明: ['none'] };""",
    """    setClock('01/16 21:00');
    roundLessons(R2).forEach((l, i) => assignedNames(l, R2).forEach((n, k) => { if (stage === 'final' && l.id === 8 && k === 1) return; completeReview(R2, l, n, i + k + 3); }));
    const hold = { 驗收者一: ['draft'], 陳怡君: ['none'], 林小明: ['none'] };""")
rep("""  if (at('done')) {
    setClock('01/18 21:00');""",
    """  if (at('done')) {
    /* 補驗輪公告後，通過的教案由家長補送總驗，再由組長加派驗收者 */
    setClock('01/17 09:00');
    roundLessons(R2).forEach(l => { state.results[R2][l.id] = { value: l.id === 8 ? '補驗' : '通過', confirmed: true, reviewLocked: true }; });
    publishResults(R2);
    setClock('01/17 12:00'); demoRevision(3, ['plan', 'slides', 'ws'], '補驗：重寫課程目標與評量方式。'); doSubmitFamily('總驗', '電光', '電光家長');
    setClock('01/17 13:00'); autoAssign('總驗', 2);
    setClock('01/17 21:00'); assignedNames(lessonById(3), '總驗').forEach((n, k) => completeReview('總驗', lessonById(3), n, k));
    setClock('01/18 21:00');""")
rep("    roundLessons('初驗').forEach(l => { state.results['初驗'][l.id] = { value: [3, 8].includes(l.id) ? '補驗' : '通過', confirmed: true }; });\n    publishResults('初驗');",
    "    roundLessons('初驗').forEach(l => { state.results['初驗'][l.id] = { value: [3, 8].includes(l.id) ? '補驗' : '通過', confirmed: true, reviewLocked: true }; });\n    publishResults('初驗');")
rep("    roundLessons('總驗').forEach(l => { state.results['總驗'][l.id] = { value: l.id === 8 ? '補驗' : '通過', confirmed: true }; });",
    "    roundLessons('總驗').forEach(l => { state.results['總驗'][l.id] = { value: '通過', confirmed: true, reviewLocked: true }; });")

# ---------------------------------------------------------------- 家內教案
rep("""  if (scopeOf(l, round) === 'excluded') return chip('不參與驗收', 'locked');
  if (notInReview(l)) return `${chip('本期不進驗收', 'idle')}<small>初驗送出後才新增</small>`;
  const sub = submission(round, l.family);""", """  if (scopeOf(l, round) === 'excluded') return chip('不參與驗收', 'locked');
  if (notInReview(l)) return `${chip('本期不進驗收', 'idle')}<small>初驗送出後才新增</small>`;
  if (round === '總驗' && finalGate(l) && !isSubmitted(l, round)) return chip(finalGate(l), finalGate(l) === '補驗未通過' ? 'alert' : 'active');
  const sub = submission(round, l.family);
  if (sub && !isSubmitted(l, round) && willSubmit(l, round) && isLive(round) && !state.resultsPublished[round] && !f01Gate('submit', round)) return chip('可補送', 'active');""")
rep("""  if (fz) paper += own && round === activeRound() ? `<small class="lock-note">${LOCK_SVG}已送驗，已鎖定</small>` : '';
  else if (own && ctx.canWrite && round === '總驗' && round === activeRound() && isSubmitted(l, '初驗')) paper +=""",
    """  if (fz) paper += own && isLive(round) ? `<small class="lock-note">${LOCK_SVG}已送驗，已鎖定</small>` : '';
  else if (own && round === '總驗' && finalGate(l)) paper += `<small class="muted">${finalGate(l)}</small>`;
  else if (own && ctx.canWrite && round === '總驗' && round === activeRound() && finalEligible(l)) paper +=""")
rep("  else if (own && ctx.canWrite && round === activeRound()) paper += `<small>${lockApplies(l)",
    "  else if (own && ctx.canWrite && isLive(round)) paper += `<small>${lockApplies(l)")
rep("const rvs = revisionOf(l.id), needRev = round === '總驗' && isSubmitted(l, '初驗') && !notInReview(l);",
    "const rvs = revisionOf(l.id), needRev = round === '總驗' && finalEligible(l) && !notInReview(l);")
rep("${round === '總驗' && isSubmitted(l, '初驗') && !isSubmitted(l, '總驗') ? `<small>${revisionOf(l.id) ? '修改版已上傳' : '尚未上傳修改版'}・回饋",
    "${round === '總驗' && finalEligible(l) && !isSubmitted(l, '總驗') ? `<small>${revisionOf(l.id) ? '修改版已上傳' : '尚未上傳修改版'}・回饋")
rep("${ctx.isParent && !submission(round, l.family) && round === activeRound() && !notInReview(l) ?",
    "${ctx.isParent && !submission(round, l.family) && isLive(round) && !notInReview(l) ?")
rep("""  const ctx = famCtx(), round = ui.familyRound, all = familyLessons(ctx.f), sub = submission(round, ctx.f), m = me();""",
    """  const ctx = famCtx(); if (!famRounds(ctx.f).includes(ui.familyRound)) ui.familyRound = activeRound();
  const round = ui.familyRound, all = famRound(ctx.f, round), sub = submission(round, ctx.f), m = me();""")
rep("""  const included = all.filter(l => willSubmit(l, round)), excluded = all.filter(l => !willSubmit(l, round));
  const roundOpen = round === '初驗' || state.resultsPublished['初驗'];""",
    """  const included = all.filter(l => willSubmit(l, round)), excluded = all.filter(l => planPhase(l, round) === 'excluded');
  const late = sub && !state.resultsPublished[round] && isLive(round) && !f01Gate('submit', round) ? all.filter(l => willSubmit(l, round) && !isSubmitted(l, round)) : [];
  const roundOpen = round === '初驗' || (round === R2 ? !!state.remedial : !!state.resultsPublished['初驗']);""")
rep("""  const bar = ctx.isParent && roundOpen && !sub && round === activeRound() ? `""",
    """  const bar = ctx.isParent && late.length ? `<div class="sticky-bar"><div class="sum"><span>可補送 <b>${late.length}</b> 份</span></div><button class="btn primary" onclick="openSubmitFamily()">補送${ctx.f}家${round}</button></div>` : ctx.isParent && roundOpen && !sub && isLive(round) ? `""")
rep("""`<div class="tabs" role="tablist">${ROUNDS.map(r => `<button class="${r === round ? 'on' : ''}" onclick="ui.familyRound='${r}';renderMain()">${r}</button>`).join('')}</div>""",
    """`<div class="tabs" role="tablist">${famRounds(ctx.f).map(r => `<button class="${r === round ? 'on' : ''}" onclick="ui.familyRound='${r}';renderMain()">${r}</button>`).join('')}</div>""")
rep("""  const keys = (ui.fphase === 'all' ? Object.keys(PHASES) : [ui.fphase]).filter(k => ui.fphase !== 'all' || familyLessons(ctx.f).some(l => planPhase(l, round) === k));""",
    """  const keys = (ui.fphase === 'all' ? Object.keys(PHASES) : [ui.fphase]).filter(k => ui.fphase !== 'all' || famRound(ctx.f, round).some(l => planPhase(l, round) === k));""")
rep("""    const g = visible.filter(l => planPhase(l, round) === k), total = familyLessons(ctx.f).filter(l => planPhase(l, round) === k).length;""",
    """    const g = visible.filter(l => planPhase(l, round) === k), total = famRound(ctx.f, round).filter(l => planPhase(l, round) === k).length;""")
rep("""  const ctx = famCtx(), round = ui.familyRound, all = familyLessons(ctx.f);
  const rows = all.filter(l => l.title.toLowerCase().includes(ui.fq.toLowerCase()) && (!ui.fcat || l.category === ui.fcat) && (!ui.fauthor || l.author === ui.fauthor));
  const visible = rows.filter(l => !ctx.isParent || ui.fphase === 'all' || planPhase(l, round) === ui.fphase);
  $('planContent')""", """  const ctx = famCtx(), round = ui.familyRound, all = famRound(ctx.f, round);
  const rows = all.filter(l => l.title.toLowerCase().includes(ui.fq.toLowerCase()) && (!ui.fcat || l.category === ui.fcat) && (!ui.fauthor || l.author === ui.fauthor));
  const visible = rows.filter(l => !ctx.isParent || ui.fphase === 'all' || planPhase(l, round) === ui.fphase);
  $('planContent')""")
rep("""  const ctx = famCtx(), round = ui.familyRound, all = familyLessons(ctx.f);
  if (round === '總驗') {
    const miss = all.filter(l => willSubmit(l, round) && !revComplete(l));""",
    """  const ctx = famCtx(), round = ui.familyRound, all = famRound(ctx.f, round), prev = submission(round, ctx.f);
  if (round === '總驗') {
    const miss = all.filter(l => willSubmit(l, round) && !isSubmitted(l, round) && !revComplete(l));""")
rep("""  const inc = all.filter(l => willSubmit(l, round)), exc = all.filter(l => scopeOf(l, round) === 'excluded'), late = all.filter(l => scopeOf(l, round) !== 'excluded' && notInReview(l));""",
    """  const inc = all.filter(l => willSubmit(l, round) && !isSubmitted(l, round)), exc = prev ? [] : all.filter(l => scopeOf(l, round) === 'excluded'), late = prev ? [] : all.filter(l => scopeOf(l, round) !== 'excluded' && notInReview(l));""")
rep("""    sub: `${state.term}・${ctx.f}家`, title: `確認送出${round}`, size: '',""",
    """    sub: `${state.term}・${ctx.f}家`, title: prev ? `確認補送${round}` : `確認送出${round}`, size: '',""")
rep("""    confirmLabel: `確認並送出${ctx.f}家${round}`, cancelLabel: '返回修改',
    onConfirm: () => {
      const btn = $('confirmGo'); if (btn) btn.disabled = true;
      const n = doSubmitFamily(round, ctx.f, me().name);
      renderMain(); toast(`已送出${ctx.f}家${round}：${n} 份進入驗收`);""",
    """    confirmLabel: `確認並${prev ? '補送' : '送出'}${ctx.f}家${round}`, cancelLabel: '返回修改',
    onConfirm: () => {
      const btn = $('confirmGo'); if (btn) btn.disabled = true;
      const n = doSubmitFamily(round, ctx.f, me().name);
      if (!n) return;
      renderMain(); toast(`已${prev ? '補送' : '送出'}${ctx.f}家${round}：${n} 份進入驗收`);""")

# ---------------------------------------------------------------- 我的驗收任務
rep("""  const m = me(), round = ui.taskRound, sections = [];
  if (has('撰寫者')) {
    const mine = currentLessons().filter(l => l.author === m.name);""",
    """  if (!roundsOn().includes(ui.taskRound)) ui.taskRound = activeRound();
  const m = me(), round = ui.taskRound, sections = [];
  if (has('撰寫者')) {
    const mine = currentLessons().filter(l => l.author === m.name && (round !== R2 || inR2(l)));""")
rep("""pub = publishedResult(l, round), fb = feedbackOf(l.id).filter(f => !f.comment), pend = fb.filter(f => f.status === '待處理').length;""",
    """pub = publishedResult(l, round), fb = feedbackOf(l.id, isInit(round) ? round : undefined).filter(f => !f.comment), pend = fb.filter(f => f.status === '待處理').length;""")
rep("""      const fbCell = round === '初驗' && pub ? (fb.length ? chip(`${fb.length - pend}/${fb.length} 已處理`, pend ? 'active' : 'done') : '<span class="muted small">沒有需處理的回饋</span>') : round === '總驗' && isSubmitted(l, '初驗') && state.resultsPublished['初驗'] ?""",
    """      const fbCell = isInit(round) && pub ? (fb.length ? chip(`${fb.length - pend}/${fb.length} 已處理`, pend ? 'active' : 'done') : '<span class="muted small">沒有需處理的回饋</span>') : round === '總驗' && finalGate(l) ? chip(finalGate(l), finalGate(l) === '補驗未通過' ? 'alert' : 'active') : round === '總驗' && isSubmitted(l, '初驗') && state.resultsPublished['初驗'] ?""")
rep("""onclick="openAuthorLesson(${l.id},'${round}')">${pub && round === '初驗' ? '查看回饋' : '查看'}</button>""",
    """onclick="openAuthorLesson(${l.id},'${round}')">${pub && isInit(round) ? '查看回饋' : '查看'}</button>""")
rep("""<th>${round}送出</th><th>驗收結果</th><th>${round === '初驗' ? '回饋處理' : '總驗修改版'}</th>""",
    """<th>${round}送出</th><th>驗收結果</th><th>${isInit(round) ? '回饋處理' : '總驗修改版'}</th>""")
rep("""  return pageHead('我的驗收任務', `${state.term}・依你的角色顯示自己教案的結果與分配給你的驗收工作。`) + `<div class="tabs">${ROUNDS.map(""",
    """  return pageHead('我的驗收任務', `${state.term}・依你的角色顯示自己教案的結果與分配給你的驗收工作。`) + `<div class="tabs">${roundsOn().map(""")

# 撰寫者查看結果與回饋
rep("""  const l = lessonById(id), pub = publishedResult(l, round), fb = feedbackOf(id), canEdit = round === '初驗' && pub && !isSubmitted(l, '總驗');
  const items = round === '初驗' && pub ?""",
    """  const l = lessonById(id), pub = publishedResult(l, round), fb = feedbackOf(id, isInit(round) ? round : undefined), canEdit = isInit(round) && pub && !isSubmitted(l, '總驗') && !(round === '初驗' && inR2(l) && isSubmitted(l, R2));
  const items = isInit(round) && pub ?""")
_a = src.index('function openAuthorLesson('); _b = src.index('function setFb(', _a)
_blk = src[_a:_b]
assert _blk.count("${feedbackSource(l, f) ? chip(feedbackSource(l, f), 'idle', 1) : ''}") == 1
src = src[:_a] + _blk.replace("${feedbackSource(l, f) ? chip(feedbackSource(l, f), 'idle', 1) : ''}", "${feedbackSource(l, f, isInit(round) ? round : undefined) ? chip(feedbackSource(l, f, isInit(round) ? round : undefined), 'idle', 1) : ''}") + src[_b:]
rep("""onchange="setFb(${id},${f.id},this.value)" aria-label="處理狀態">""",
    """onchange="setFb(${id},${f.id},this.value,'${round}')" aria-label="處理狀態">""")
rep("""oninput="setFbReason(${id},${f.id},this.value)">""",
    """oninput="setFbReason(${id},${f.id},this.value,'${round}')">""")
rep("""'<p class="muted">這份教案沒有需要處理的回饋。</p>') : round === '初驗' ? '<div class="banner locked"><b>結果尚未公告</b>""",
    """'<p class="muted">這份教案沒有需要處理的回饋。</p>') : isInit(round) ? '<div class="banner locked"><b>結果尚未公告</b>""")
rep("""${state.resultsPublished['初驗'] && isSubmitted(l, '初驗') && !isSubmitted(l, '總驗') && l.author === me().name ? `<button class="btn" onclick="closeModal();openRevision(${id})">上傳總驗修改版</button>` : ''}""",
    """${finalEligible(l) && !isSubmitted(l, '總驗') && l.author === me().name ? `<button class="btn" onclick="closeModal();openRevision(${id})">上傳總驗修改版</button>` : ''}""")
rep("""function setFb(id, fid, v) { const f = feedbackOf(id).find(x => x.id === fid); f.status = v; if (!['部分修改', '不修改'].includes(v)) f.reason = ''; openAuthorLesson(id, '初驗'); }
function setFbReason(id, fid, v) { feedbackOf(id).find(x => x.id === fid).reason = v; }""",
    """function setFb(id, fid, v, round = '初驗') { const f = feedbackOf(id, round).find(x => x.id === fid); f.status = v; if (!['部分修改', '不修改'].includes(v)) f.reason = ''; openAuthorLesson(id, round); }
function setFbReason(id, fid, v, round = '初驗') { feedbackOf(id, round).find(x => x.id === fid).reason = v; }""")

# ---------------------------------------------------------------- 驗收工作區
rep("const wsLocked = (round, id) => !!resultOf(round, id).confirmed;",
    "/* 組長鎖定過的結果，驗收者就不能再改；之後組長解鎖更正也不會重新開放驗收者（F07 決策 5） */\nconst wsLocked = (round, id) => { const r = resultOf(round, id); return !!(r.confirmed || r.reviewLocked); };")
rep("function collectWs() { const l = lessonById(ws.id); return ws.round === '初驗' ?",
    "function collectWs() { const l = lessonById(ws.id); return isInit(ws.round) ?")
rep("  round === '初驗' ? openInitial(l) : openFinal(l);\n  setWsStatus();",
    "  isInit(round) ? openInitial(l) : openFinal(l);\n  setWsStatus();")
rep("""  const name = me().name, rec = recordOf('初驗', l.id, name), readonly = ws.locked, std = stdVersion('初驗', versionFor(l, '初驗'));""",
    """  const name = me().name, round = ws.round, rec = recordOf(round, l.id, name), readonly = ws.locked, std = stdVersion(round, versionFor(l, round));""")
rep("""<small>${state.term}・初驗・${l.family}家</small><b>${esc(l.title)}</b></div><button class="x" onclick="tryCloseWorkspace()" aria-label="關閉">×</button></div><div class="db"><div class="split">${docPreview(l, '初驗')}""",
    """<small>${state.term}・${round}・${l.family}家</small><b>${esc(l.title)}</b></div><button class="x" onclick="tryCloseWorkspace()" aria-label="關閉">×</button></div><div class="db"><div class="split">${docPreview(l, round)}""")
rep("function completeWs() { ws.round === '初驗' ? completeInitial(ws.id) : completeFinal(ws.id); }",
    "function completeWs() { isInit(ws.round) ? completeInitial(ws.id) : completeFinal(ws.id); }")

# completeInitial: 以 ws.round 取代寫死的「初驗」
start = src.index('function completeInitial(id) {')
end = src.index('function openFinal(l) {')
block = src[start:end]
block = block.replace("function completeInitial(id) {\n", "function completeInitial(id) {\n  const round = ws.round;\n", 1)
block = block.replace("stdVersion('初驗', versionFor(l, '初驗'))", "stdVersion(round, versionFor(l, round))")
block = block.replace("recordOf('初驗', id, me().name)", "recordOf(round, id, me().name)")
block = block.replace("resultOf('初驗',", "resultOf(round,")
block = block.replace("'更新這份初驗的結果？' : '完成這份初驗？'", "`更新這份${round}的結果？` : `完成這份${round}？`")
block = block.replace("confirmLabel: wasDone ? '更新結果' : '完成初驗'", "confirmLabel: wasDone ? '更新結果' : '完成' + round")
block = block.replace("upsertRecord('初驗', id,", "upsertRecord(round, id,")
block = block.replace("feedbackFromDraft(l, me().name, draft); afterComplete('初驗', id, wasDone);", "feedbackFromDraft(l, me().name, draft, round); afterComplete(round, id, wasDone);")
block = block.replace("初驗，加權分數", "${round}，加權分數")
if "'初驗'" in block:
    raise SystemExit('completeInitial still contains a hard-coded round:\n' + block)
src = src[:start] + block + src[end:]

# ---------------------------------------------------------------- 本期驗收管理
rep("const ADMIN_TABS = [['overview', '總覽'], ['初驗', '初驗'], ['總驗', '總驗']];",
    "const adminTabs = () => [['overview', '總覽'], ...roundsOn().map(r => [r, r])];")
rep("  if (!ADMIN_TABS.some(([k]) => k === ui.adminTab)) ui.adminTab = 'overview';",
    "  if (!adminTabs().some(([k]) => k === ui.adminTab)) ui.adminTab = 'overview';")
rep("    `<div class=\"tabs\">${ADMIN_TABS.map(", "    `<div class=\"tabs\">${adminTabs().map(")
rep("const expectedFamilies = round => FAMILIES.filter(f => submission(round, f) || familyLessons(f).some(l => round === '初驗' ? willSubmit(l, round) : isSubmitted(l, '初驗')));",
    "const expectedFamilies = round => FAMILIES.filter(f => submission(round, f) || familyLessons(f).some(l => round === '總驗' ? finalEligible(l) : willSubmit(l, round)));")
rep("  return `<div class=\"grid2\">${card('初驗')}${card('總驗')}</div>",
    "  return `<div class=\"grid2\">${roundsOn().map(card).join('')}</div>")
rep("""const ls = s ? s.ids.map(lessonById) : familyLessons(f).filter(l => isSubmitted(l, '初驗'));""",
    """const ls = s ? s.ids.map(lessonById) : familyLessons(f).filter(l => finalEligible(l));""")
rep("""<td>${s ? `${s.at}<small>${esc(s.by)}</small>` : '—'}</td>""",
    """<td>${s ? `${s.at}<small>${esc(s.by)}</small>${(s.added || []).filter(a => a.ids.length).map(a => `<small>補送 ${a.ids.length} 份・${a.at}</small>`).join('')}` : '—'}</td>""")

# ④ 結果與公告：整段換成支援批次鎖定、解鎖更正、更正公告、發布紀錄、開啟補驗輪
start = src.index('function resultsPage(round) {')
end = src.index('/* ===================== 教案管理 ===================== */')
src = src[:start] + (HERE / 'results_block.js').read_text(encoding='utf-8') + '\n' + src[end:]

# ---------------------------------------------------------------- 訊息公告
rep("""<span class="date">${a.date}・教案組・對象：${audienceLabel(a)}</span>""",
    """<span class="date">${a.date}・教案組・對象：${audienceLabel(a)}${isManager() && a.delivery?.failed.length ? `<span class="alert-t">・Email 失敗 ${a.delivery.failed.length} 位</span>` : ''}</span>""")
rep("""<div class="ann-body">${esc(a.body)}""",
    """<div class="ann-body"><div style="white-space:pre-line">${esc(a.body)}</div>${deliveryHtml(a)}""")
rep("""    if (has('撰寫者')) { const mine = currentLessons().filter(l => l.author === m.name && publishedResult(l, round)); if (mine.length) { const p = round === '初驗' ? mine.reduce((t, l) => t + feedbackOf(l.id).filter(""",
    """    if (has('撰寫者')) { const mine = currentLessons().filter(l => l.author === m.name && publishedResult(l, round)); if (mine.length) { const p = isInit(round) ? mine.reduce((t, l) => t + feedbackOf(l.id, round).filter(""")
rep("""    result: [`${state.term}${round}結果公告`, round === '初驗' ? `""",
    """    result: [`${state.term}${round}結果公告`, round === R2 ? '' : round === '初驗' ? `""")
rep("""  ann = { round, key, title, body, roles: [...ANN_TEMPLATES[key].roles], families: [],""",
    """  ann = { round, key, title, body, roles: [...ANN_TEMPLATES[key].roles], families: key === 'result' && round === R2 ? uniq(roundLessons(R2).map(l => l.family)) : [],""")
rep("""<span class="flabel">公告輪次</span><div class="seg" style="margin-bottom:14px">${ROUNDS.map(""",
    """<span class="flabel">公告輪次</span><div class="seg" style="margin-bottom:14px">${roundsOn().map(""")
rep("""  pushAnnouncement({ title: ann.title.trim(), body: ann.body.trim(), audience: { roles: [...ann.roles], families: [...ann.families] }, action });""",
    """  const annId = state.nextAnnouncementId;
  pushAnnouncement({ title: ann.title.trim(), body: ann.body.trim(), audience: { roles: [...ann.roles], families: [...ann.families] }, action, delivery: ann.email ? makeDelivery(annRecipients().map(m => m.name)) : null });
  if (openingRes) recordFirstPublication(ann.round, me().name, annId);""")


# ---------------------------------------------------------------- F01 時程層
# 補驗輪不設截止時間（F07 決策 2）：只要本期時程已設定就開放
rep("""function f01Gate(kind, round = activeRound()) {
  if (!f01Ready()) return '本期時程尚未設定完成。';""", """function f01Gate(kind, round = activeRound()) {
  if (!f01Ready()) return '本期時程尚未設定完成。';
  if (round === R2) return '';""")
rep("completeInitial = function (id) { if (ws && f01Check(ws.f01Context, 'review', '初驗')) f01Base.completeInitial(id); };",
    "completeInitial = function (id) { if (ws && f01Check(ws.f01Context, 'review', ws.round)) f01Base.completeInitial(id); };")
# Fixtures may be selected by URL/test code, never by a product-stage toolbar.
rep("""renderProtobar = function () {
  f01Base.renderProtobar(); $('stageSel').closest('label').style.display = 'none';
};""", """function f07SetStage(stage) {
  if (!Object.prototype.hasOwnProperty.call(STAGES, stage)) throw new Error('Unknown F07 fixture');
  const keep = { persona: ui.persona, route: ui.route };
  f01Building = true; try { f01Base.setStage(stage); } finally { f01Building = false; }
  state.schedule = { initialSubmit: '2027-01-08T23:59', initialReview: '2027-01-10T23:59', finalSubmit: '2027-01-18T23:59', finalReview: '2027-01-20T23:59' };
  state.cycleHistory = {}; f01OldTerm = null; f01Opening = null;
  ui.persona = keep.persona; ui.route = navAvailable(keep.route) ? keep.route : defaultRoute(); render();
}
renderProtobar = function () {
  f01Base.renderProtobar(); $('stageSel').closest('label').style.display = 'none';
};""")
# Hide inherited test buttons too; scripts can prepare data without product UI.
src = src.replace('</style>', '.proto { display:none !important; }\n</style>', 1)
rep("f01DemoReset();\n\n</script>", """f01DemoReset();
const f07Fixture = new URLSearchParams(location.search).get('scenario') || 'result';
f07SetStage(f07Fixture);
ui.persona = 'leader'; go('admin-review', { adminTab: '初驗' }); ui.roundStep['初驗'] = 'results'; render();

</script>""")

# 關閉視窗後清掉該視窗的操作身分；否則換角色後，「模擬其餘驗收完成」等操作會被上一個視窗的身分擋下
rep("""  f01Base.closeModal();
  if (restore) {""", """  f01Base.closeModal(); f01ModalContext = null;
  if (restore) {""")

import runpy
src = runpy.run_path(str(HERE / 'decisions.py'))['apply'](src, HERE)

path.write_text(src, encoding='utf-8')
print('built', path)
