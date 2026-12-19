/* F01 working overlay. Master/source remain immutable. See CHANGE.md. */
const F01_FIELDS = [
  ['initialSubmit', '初驗送件截止'], ['initialReview', '初驗驗收截止'],
  ['finalSubmit', '總驗送件截止'], ['finalReview', '總驗驗收截止']
];
const F01_PHRASE = '新的一期我來啦！';
let f01Opening = null, f01ModalContext = null, f01WriteContext = null, f01Building = false;
let f01OldTerm = null, f01Clock = '2027-01-07T20:00';
let f01FocusOrigin = null;
const f01Base = {
  renderMain, renderProtobar, openModal, closeModal, confirmDialog, isArchived, setStage, defaultRoute,
  openUpload, confirmUpload, saveEdit, openSubmitFamily, doSubmitFamily,
  openWorkspace, saveDraftWs, completeInitial, completeFinal, upsertRecord,
  openRevision, saveRevision, setFb, setFbReason, revFb, revPick, revDemo, revRemove,
  settings: ROUTES.settings, uploadSamples
};
function f01Ready() { return F01_FIELDS.every(([k]) => !!state.schedule?.[k]); }
function f01Time(v) { return Date.parse(v + ':00+08:00'); }
function f01Gate(kind, round = activeRound()) {
  if (!f01Ready()) return '本期時程尚未設定完成。請等教案組長設定四個截止時間後再操作。';
  const key = (round === '初驗' ? 'initial' : 'final') + (kind === 'review' ? 'Review' : 'Submit');
  if (f01Time(f01Clock) >= f01Time(state.schedule[key])) return `${round}${kind === 'review' ? '驗收' : '送件'}已截止，目前不能${kind === 'review' ? '儲存或送出驗收' : '上傳、換檔或送件'}。`;
  return '';
}
function f01Check(ctx, kind, round) {
  if (ctx && ctx.term !== state.term) { toast('目前已切換期別，舊期停止接受修改；已保存的草稿仍留在舊期。'); return false; }
  if (ctx?.persona != null && ctx.persona !== ui.persona) { toast('目前登入身分已變更，請重新開啟操作。'); return false; }
  const error = kind && f01Gate(kind, round);
  if (error) { toast(error); return false; }
  return true;
}
function f01Context() { return { term: state.term, persona: ui.persona }; }
defaultRoute = function () { const r = f01Base.defaultRoute(); return navAvailable(r) ? r : 'search'; };
uploadSamples = function () {
  const samples = f01Base.uploadSamples();
  samples[0].file = samples[0].file.replace(/^2027冬/, state.term.replace(' ', ''));
  return samples;
};
openModal = function (...args) {
  f01ModalContext = f01Context(); f01Base.openModal(...args);
};
closeModal = function () {
  const restore = $('modalBox').classList.contains('f01-cycle-dialog') && $('modal').classList.contains('open');
  f01Base.closeModal();
  if (restore) {
    $('modalBox').removeAttribute('aria-labelledby');
    const target = f01FocusOrigin?.isConnected ? f01FocusOrigin : document.querySelector('[aria-label="使用者選單"]');
    target?.focus();
  }
};
document.addEventListener('keydown', e => {
  if (e.key !== 'Tab' || !$('modal').classList.contains('open') || !$('modalBox').classList.contains('f01-cycle-dialog')) return;
  const items = [...$('modalBox').querySelectorAll('button:not([disabled]),input:not([disabled]),[tabindex="0"]')].filter(el => el.getClientRects().length);
  const first = items[0], last = items[items.length-1];
  if (e.shiftKey && (document.activeElement === first || document.activeElement === $('f01DialogTitle'))) { e.preventDefault();last?.focus(); }
  else if (!e.shiftKey && document.activeElement === last) { e.preventDefault();first?.focus(); }
});
confirmDialog = function (opts) {
  const ctx = { ...(f01ModalContext && $('modal').classList.contains('open') ? f01ModalContext : f01Context()) };
  const fn = opts.onConfirm;
  f01Base.confirmDialog({ ...opts, onConfirm: fn ? () => {
    if (!f01Check(ctx)) return;
    f01WriteContext = ctx; try { fn(); } finally { f01WriteContext = null; }
  } : null });
};
// Preserve previously public content without publishing unapproved old lessons.
isArchived = l => !!l.publicBeforeCycle || f01Base.isArchived(l);
function f01Pending() {
  return ROUNDS.some(r => currentLessons().some(l => isSubmitted(l, r) && !publishedResult(l, r)));
}
function f01ScheduleHtml() {
  const can = has('教案組長'), ready = f01Ready();
  const filled = F01_FIELDS.filter(([k]) => state.schedule?.[k]).length;
  const header = `<div class="card-head"><div><div class="ct">本期時程</div><p class="small muted f01-caption">${state.term}・台北時間</p></div>${chip(ready ? '已設定' : '尚未完成', ready ? 'done' : 'idle')}</div>`;
  if (!can) return `<section class="card" id="f01ScheduleCard">${header}<p>由本期教案組長設定。你目前使用管理帳號，可在這裡查看時程。</p><dl class="kv">${F01_FIELDS.map(([k,label]) => `<dt>${label}</dt><dd>${state.schedule?.[k] ? esc(state.schedule[k].replace('T',' ')) : '<span class="muted">尚未設定</span>'}</dd>`).join('')}</dl><p class="small muted">四項時間設定完成前，驗收相關功能尚未開放。成員管理、驗收標準與教案檢索仍可使用。</p></section>`;
  return `<section class="card" id="f01ScheduleCard">${header}
    <p id="f01ScheduleHelp">請依初驗、總驗兩輪填寫時間。四項儲存完整後，驗收相關功能才會依角色與輪次開放。</p>
    <div class="f01-rounds">${['初驗','總驗'].map((round,i) => `<fieldset class="f01-round"><legend>${round}</legend>${F01_FIELDS.slice(i*2,i*2+2).map(([k,label],j) => `<label class="f01-date"><span class="flabel">${label}<span class="small muted">（必填）</span></span><input class="ctl full" type="datetime-local" id="f01_${k}" value="${esc(state.schedule?.[k] || '')}" aria-describedby="f01ScheduleHelp f01_help_${k}" oninput="f01ScheduleProgress()"><small class="muted" id="f01_help_${k}">${j===0 ? '這一輪的教案送件時間' : '這一輪的驗收完成時間'}</small></label>`).join('')}</fieldset>`).join('')}</div>
    <p class="f01-form-status" id="f01ScheduleProgress" role="status">已儲存 ${filled}/4 項${ready ? '' : '；尚未開放驗收'}</p>
    <p class="field-error" id="f01ScheduleError" role="alert"></p><div class="f01-save-row"><span class="small muted">可以先保存部分時間；四項未齊前仍不開放。</span><button class="btn primary" onclick="f01SaveSchedule()">儲存時程</button></div>
    <p class="f01-proposal-note">工作副本說明：時間順序與截止邊界仍為 Open 試作方案，尚未產品定案。</p></section>`;
}
function f01ScheduleProgress() {
  if (!$('f01ScheduleProgress')) return;
  const values = F01_FIELDS.map(([k]) => $('f01_' + k).value);
  const changed = F01_FIELDS.some(([k],i) => values[i] !== (state.schedule?.[k] || ''));
  const missing = F01_FIELDS.filter((_,i) => !values[i]).map(([,label]) => label);
  $('f01ScheduleProgress').textContent = `已填 ${4-missing.length}/4 項${changed ? '・尚未儲存' : '・與已儲存內容相同'}${missing.length ? '。尚缺：'+missing.join('、') : '。四項齊全，請儲存套用。'}`;
  F01_FIELDS.forEach(([k]) => $('f01_' + k).removeAttribute('aria-invalid'));
  $('f01ScheduleError').textContent = '';
}
ROUTES.settings = function () {
  const m = me();
  return pageHead('設定', `目前期別：${state.term}`) + `<section class="card"><div class="ct">基本資訊</div><dl class="kv"><dt>名稱</dt><dd>${esc(m.name)}</dd><dt>身分</dt><dd>${m.admin ? '管理帳號（可開期）' : [...m.roles].join('、') || '尚無本期身分'}</dd><dt>現行期</dt><dd><strong id="f01ActiveTerm">${state.term}</strong></dd></dl></section>` +
    (m.admin || has('教案組長') ? f01ScheduleHtml() : '') +
    (m.admin ? `<section class="danger-zone"><h3>期別管理</h3><p>開始新一期後全站立即切換，${state.term} 驗收資料保留但停止修改，暫不提供切回查看。</p><p class="small">這個動作無法自行復原；開錯期需請後台工程師處理。</p><button class="btn danger" onclick="openNewTerm()">開始新的一期</button></section>` : '');
};
function f01SaveSchedule() {
  if (!has('教案組長') || !f01Check(f01Context())) { toast('只有本期教案組長可以設定時程。'); return; }
  const d = Object.fromEntries(F01_FIELDS.map(([k]) => [k, $('f01_' + k).value]));
  const filled = F01_FIELDS.filter(([k]) => d[k]);
  const invalid = filled.find(([k]) => !Number.isFinite(f01Time(d[k])));
  const reversed = filled.find(([k], i) => i > 0 && f01Time(d[k]) <= f01Time(d[filled[i - 1][0]]));
  if (invalid || reversed) {
    const [key,label] = invalid || reversed;
    const input = $('f01_' + key); input.setAttribute('aria-invalid','true'); input.setAttribute('aria-describedby',`f01_help_${key} f01ScheduleError`);
    $('f01ScheduleError').textContent = invalid ? `${label}：請填寫有效時間。` : `試作時間順序：${label}須晚於前一項截止時間，請調整標示欄位。`;
    input.focus(); return;
  }
  state.schedule = d; render(); toast(f01Ready() ? '本期時程已儲存。驗收操作仍依角色與輪次條件開放。' : '已保存目前時程；尚缺截止時間，驗收功能仍未開放。');
}
nextTermName = function () {
  const match = /^(\d+)\s+(冬|夏)$/.exec(state.term);
  if (!match) return null;
  return match[2] === '冬' ? `${match[1]} 夏` : `${Number(match[1]) + 1} 冬`;
};
openNewTerm = function () {
  if (!me().admin) { toast('只有管理帳號可以開始新的一期。'); return; }
  const next = nextTermName(); if (!next) { toast('目前期別格式異常，請聯絡後台工程師。'); return; }
  f01FocusOrigin = document.activeElement;
  f01Opening = { ...f01Context(), next, consumed: false };
  openModal(`<div class="dh"><div><small>期別管理</small><h2 id="f01DialogTitle" tabindex="-1">開始新的一期</h2></div><button class="x" onclick="closeModal()" aria-label="關閉">×</button></div><div class="db">
    <div class="f01-cycle-target"><span class="small muted">目前期別 → 系統自動建立的新期別</span><strong>${state.term} → ${next}</strong></div>
    <div class="f01-impact"><section><h3>立即生效</h3><p>全站切換到 ${next}。${state.term} 停止修改，舊期驗收資料暫不顯示，也無法切回。</p></section><section><h3>資料仍保留</h3><p>舊期資料與已存草稿保留；教案檢索、公開教案與收藏仍可使用。</p></section><section><h3>新期從這裡開始</h3><p>成員需重新新增／匯入；初驗、總驗沿用最後正式採用標準，各為 v1，草稿留舊期。組長另設四個截止時間，完成前驗收不開放。</p></section></div>
    ${f01Pending() ? '<div class="f01-pending" id="f01PendingWarning"><b>本期仍有未完成驗收，仍可開期</b><p>這些驗收會留在舊期並停止修改，已保存草稿會保留。請確認團隊已準備好切換。</p></div>' : ''}
    <p class="f01-irreversible"><strong>無法自行復原。</strong>開錯期須請後台工程師處理。</p>
    <label><span class="flabel">請輸入「新的一期我來啦！」以確認</span><input class="ctl full" id="ntConfirm" aria-describedby="f01PhraseHelp ntErr" autocomplete="off" oninput="syncNewTerm()"></label><p class="small muted" id="f01PhraseHelp">請包含最後的全形驚嘆號「！」；符合後才能建立新期。</p><p id="ntErr" class="field-error" role="alert"></p></div>
    <div class="df"><button class="btn" onclick="closeModal()">取消</button><button class="btn danger solid" id="ntGo" onclick="createTerm()" disabled>建立並切換到 ${next}</button></div>`, 'md');
  $('modalBox').classList.add('f01-cycle-dialog'); $('modalBox').setAttribute('aria-labelledby','f01DialogTitle');
  syncNewTerm(); $('f01DialogTitle').focus();
};
syncNewTerm = function () {
  if (!$('ntGo')) return;
  const exists = state.terms.some(t => t.name === f01Opening?.next);
  $('ntGo').disabled = !me().admin || !f01Opening || f01Opening.consumed || f01Opening.term !== state.term || exists || $('ntConfirm').value !== F01_PHRASE;
  $('ntErr').textContent = exists ? '下一期已存在，請聯絡後台工程師，不能跳過它建立其他期別。' : '';
};
createTerm = function () {
  const ctx = f01Opening;
  if (!ctx || ctx.consumed || !f01Check(ctx)) return;
  if (!me().admin || $('ntConfirm')?.value !== F01_PHRASE || state.terms.some(t => t.name === ctx.next)) return;
  ctx.consumed = true; $('ntGo').disabled = true;
  const old = state.term, name = ctx.next;
  const adopted = Object.fromEntries(ROUNDS.map(r => [r, clone(stdCurrent(r))]));
  const { cycleHistory, ...cycle } = state;
  const snapshot = clone({ ...cycle, favorites: [...state.favorites] });
  state.cycleHistory = { ...cycleHistory, [old]: snapshot };
  state.lessons.forEach(l => { if (isArchived(l)) l.publicBeforeCycle = true; });
  state.terms.forEach(t => { if (t.status === '現行期') t.status = '唯讀'; });
  state.terms.unshift({ name, status: '現行期' });
  ROUNDS.forEach(r => { state.standards[r] = { versions: [{ ...adopted[r], version: 1, name: `${name}${r}評分標準`, source: `沿用 ${old} 最後正式採用版`, adopted: NOW, by: me().name }] }; });
  state.term = name; state.members = []; state.schedule = {};
  for (const k of ['scope','submissions','assign','records','results']) state[k] = { 初驗: {}, 總驗: {} };
  for (const k of ['assignSaved','assignPublished','resultsPublished']) state[k] = { 初驗: false, 總驗: false };
  state.stdDraft = { 初驗: null, 總驗: null };
  state.stdImport = { 初驗: { file: '', parsed: false, reviewed: false }, 總驗: { file: '', parsed: false, reviewed: false } };
  state.revised = {}; state.revisions = {}; state.publishedAt = {}; state.feedback = {};
  state.announcements = []; state.bannerDismissed = {}; state.assignSkipped = null;
  state.uploadLock = { locked: false, by: me().name, at: NOW };
  ui.selAssign.clear(); ui.selResults.clear(); ui.selLessons.clear(); ui.lterm = ''; ui.add = null;
  ui.stdView = 'current'; ui.familyView = null; ui.route = 'settings';
  f01OldTerm = old; closeAllOverlays(); render(); toast(`已建立並切換到 ${name}；${old} 已停止接受修改。`);
};
// Guard both opening a form and the final write. Existing baseline permissions remain.
openUpload = function (opts) {
  const l = opts.edit && lessonById(opts.edit);
  if (l && !l.archived && l.term !== state.term) { f01Check({ term: l.term }); return; }
  if ((l ? l.term === state.term : opts.entry !== 'archive') && !f01Check(null, 'submit')) return;
  f01Base.openUpload(opts); up.f01Context = f01Context();
};
confirmUpload = function () {
  if (!f01Check(up?.f01Context, up?.data.term === state.term ? 'submit' : null)) return;
  f01Base.confirmUpload();
};
saveEdit = function () {
  if (!f01Check(up?.f01Context, lessonById(up.id)?.term === state.term ? 'submit' : null)) return;
  f01Base.saveEdit();
};
openSubmitFamily = function () { if (f01Check(null, 'submit', ui.familyRound)) f01Base.openSubmitFamily(); };
doSubmitFamily = function (...args) {
  if (!f01Building && !f01Check(f01WriteContext || f01Context(), 'submit', args[0])) return 0;
  return f01Base.doSubmitFamily(...args);
};
openWorkspace = function (id, round) {
  const l = lessonById(id);
  if (!l || !f01Check({ term: l.term }, 'review', round)) return;
  if (!has('驗收者') || !assignedNames(l, round).includes(me().name)) { toast('你沒有這份教案的驗收權限。'); return; }
  f01Base.openWorkspace(id, round); if (ws) ws.f01Context = f01Context();
};
saveDraftWs = function (then) { if (ws && f01Check(ws.f01Context, 'review', ws.round)) f01Base.saveDraftWs(then); };
completeInitial = function (id) { if (ws && f01Check(ws.f01Context, 'review', '初驗')) f01Base.completeInitial(id); };
completeFinal = function (id) { if (ws && f01Check(ws.f01Context, 'review', '總驗')) f01Base.completeFinal(id); };
upsertRecord = function (...args) {
  if (!f01Building && !f01Check(ws?.f01Context || f01ModalContext, 'review', args[0])) return null;
  return f01Base.upsertRecord(...args);
};
openRevision = function (id) { if (f01Check({ term: lessonById(id).term }, 'submit', '總驗')) { f01Base.openRevision(id); rv.f01Context = f01Context(); } };
saveRevision = function () { if (rv && f01Check(rv.f01Context, 'submit', '總驗')) f01Base.saveRevision(); };
for (const key of ['setFb', 'setFbReason', 'revFb', 'revPick', 'revDemo', 'revRemove']) {
  const wrapped = (...args) => { if (f01Check(f01ModalContext, 'submit', '總驗')) return f01Base[key](...args); };
  if (key === 'setFb') setFb = wrapped;
  if (key === 'setFbReason') setFbReason = wrapped;
  if (key === 'revFb') revFb = wrapped;
  if (key === 'revPick') revPick = wrapped;
  if (key === 'revDemo') revDemo = wrapped;
  if (key === 'revRemove') revRemove = wrapped;
}
// Demo controls are separate from the product flow and never send mail.
function f01DemoReset(done = false) {
  f01Building = true; try { f01Base.setStage(done ? 'done' : 'review'); } finally { f01Building = false; }
  state.schedule = { initialSubmit: '2027-01-08T23:59', initialReview: '2027-01-10T23:59', finalSubmit: '2027-01-15T23:59', finalReview: '2027-01-20T23:59' };
  state.cycleHistory = {};
  state.stdDraft['初驗'] = { ...clone(stdCurrent('初驗')), name: '尚未採用的草稿（不應帶到新期）', version: stdCurrent('初驗').version + 1 };
  f01Clock = '2027-01-07T20:00'; f01OldTerm = null; f01Opening = null;
  ui.persona = 'admin'; ui.route = 'settings'; render();
}
function f01LoadMembers() {
  if (!me().admin || !f01OldTerm || state.members.length) return;
  // New synthetic roster, not a copy of the previous term's member collection.
  state.members = seedMembers(); render(); toast('試用工具：已重新載入本期假名單；未發信、未操作真實帳號。');
}
function f01DemoDates() {
  const values = ['2027-02-01T23:59','2027-02-05T23:59','2027-02-10T23:59','2027-02-15T23:59'];
  F01_FIELDS.forEach(([k], i) => { const el = $('f01_' + k); if (el && !el.disabled) el.value = values[i]; });
  f01ScheduleProgress();
}
function f01OldEditor() {
  if (!f01OldTerm) return;
  openModal(`<div class="dh"><div><small>試用工具・模擬尚未關閉的舊期頁面</small><b>${f01OldTerm} 驗收草稿</b></div><button class="x" onclick="closeModal()" aria-label="關閉">×</button></div><div class="db"><p>這份表單代表切期前已開啟的畫面；按下儲存會以舊期身分送出。</p><label><span class="flabel">尚未儲存的文字</span><textarea class="ctl full" id="f01StaleText">想補充的驗收說明</textarea></label><p class="small muted">先前已保存草稿在舊期快照中；這次送出不會覆蓋它。</p><p id="f01StaleError" role="alert"></p></div><div class="df"><button class="btn" onclick="closeModal()">關閉</button><button class="btn primary" onclick="f01TryOldSave()">儲存舊期草稿</button></div>`, 'md');
}
function f01TryOldSave() {
  if (!f01Check({ term: f01OldTerm })) $('f01StaleError').textContent = '目前已切換期別。未儲存內容沒有寫入；已保存草稿仍留在舊期。';
}
function f01Coach() {
  let task, observe, why;
  if (!f01OldTerm) {
    task = '先按「開始新的一期」，先閱讀確認視窗，暫時不要輸入確認句。';
    observe = '不用看 spec，你能說出會切到哪一期、舊資料能否再改，以及開錯如何處理嗎？';
    why = '先驗證資訊是否看得懂，再測試按鈕是否能按。目標期別最醒目、影響分組呈現，確認句放最後，讓重要資訊先被看見。';
  } else if (me().admin && !state.members.length) {
    task = '確認目前已切到新期，再從既有「成員管理」新增本期組長。快速試用可用下方工具載入假名單。';
    observe = '你是否知道開期已成功？是否分得清「新期尚無成員」與「舊資料被刪除」？';
    why = '成功狀態用期別與資料狀態交代，不增加三個後續入口。此處的引導僅供 prototype 試用，不是正式產品的成功頁。';
  } else if (has('教案組長') && ui.route === 'settings') {
    task = '先只填初驗兩項並儲存，觀察狀態；再補總驗兩項、儲存。也試一次把後一項設得比前一項早。';
    observe = '你能辨別「已填」「已儲存」「驗收已開放」嗎？日期有錯時，是否能直接找到要修改的欄位？';
    why = '初驗／總驗分組減少一次讀四個相似欄位的負擔；填寫進度與儲存狀態分開，避免把輸入完成誤認為已生效。時間順序仍是 Open 試作。';
  } else {
    task = !f01Ready() ? '打開家內教案或驗收任務，再試教案檢索。時程未完成時，兩類功能的狀態應清楚不同。' : '切為撰寫者試上傳，再切家長送件；也可用下方工具模擬舊期頁面送出。';
    observe = '遇到不能操作時，你是否知道原因、誰能處理，而不是只能反覆點按鈕？';
    why = '限制操作時說明原因與負責角色；檢索仍可用，避免讓使用者誤以為整個系統關閉。';
  }
  return `<aside class="f01-coach" id="f01Coach" aria-label="原型試用引導"><div class="f01-coach-tag">試用導覽・不屬於正式產品</div><p><strong>現在做：</strong>${task}</p><p><strong>幫我觀察：</strong>${observe}</p><details><summary>這一段採用什麼設計考量？</summary><p>${why}</p><p class="small">可以直接回覆「我在＿＿畫面，以為＿＿；因為＿＿，所以不知道下一步」。你不需要先提出解法。</p></details></aside>`;
}
function f01DemoPanel() {
  return `<details class="f01-demo" id="f01Demo"><summary>🧪 F01 試用工具與操作說明（不屬於正式產品）</summary><p>這是完整 v15 的 F01 工作副本，只有瀏覽器記憶體假資料。重整會還原，不會連到測試站或正式站。</p>
    <ol><li>目前為管理帳號：按設定頁的「開始新的一期」，閱讀提醒，輸入確認句後建立。</li><li>開期後檢查新期；到「成員管理」可實際新增，或用下方工具重新載入新期假名單。這不是產品自動沿用成員。</li><li>用上方「角色預覽」切成教案組長 → 使用者選單 → 設定，填四個截止時間並儲存。也可先只填兩項，觀察驗收仍關閉。</li><li>切為撰寫者，從家內教案嘗試上傳；切為一般角色，可確認教案檢索與收藏仍可使用。</li></ol>
    <div class="row" style="flex-wrap:wrap"><button class="btn sm" onclick="f01DemoReset(false)">重設：有未完成驗收</button><button class="btn sm" onclick="f01DemoReset(true)">重設：無未完成驗收</button>
    ${f01OldTerm ? '<button class="btn sm" onclick="f01OldEditor()">模擬舊期頁面送出</button>' : ''}
    ${f01OldTerm && me().admin && !state.members.length ? '<button class="btn sm" onclick="f01LoadMembers()">試用：重新載入本期假名單</button>' : ''}
    ${has('教案組長') && ui.route === 'settings' ? '<button class="btn sm" onclick="f01DemoDates()">試用：代填四項日期（仍需儲存）</button>' : ''}</div>
    <label style="display:block;margin-top:12px">原型模擬時間（台北） <input class="ctl" type="datetime-local" id="f01Clock" value="${f01Clock}" onchange="if(this.value){f01Clock=this.value;renderMain()}"></label>
    <p class="small"><strong>Open 試作：</strong>日期先採依序遞增；各輪送件截止控制上傳／送件，驗收截止控制草稿／提交；到截止分鐘即鎖定。提醒先判斷已送驗未公布結果。這些細節仍待定案。</p>
    <p class="small">跨使用者同步、永久保存、後端交易及歸檔 script 未在本機原型驗證；原 v15 其餘功能仍是 Baseline/Open，DQ-005 保持 Open。</p></details>`;
}
renderProtobar = function () {
  f01Base.renderProtobar(); $('protobar').classList.add('f01-protobar'); $('stageSel').closest('label').style.display = 'none';
  const badge = document.createElement('span'); badge.className = 'small'; badge.textContent = 'F01 工作副本・假資料・重整還原'; $('protobar').insertBefore(badge, $('protobar').lastElementChild);
  const guide = document.createElement('button'); guide.className = 'btn sm f01-guide-button'; guide.textContent = '試用導覽'; guide.onclick = () => { $('f01Coach')?.scrollIntoView({block:'center'}); }; $('protobar').insertBefore(guide, $('protobar').lastElementChild);
};
renderMain = function () {
  const wasOpen = $('f01Demo')?.open;
  if (!navAvailable(ui.route)) ui.route = defaultRoute();
  if (['family','tasks','admin-review'].includes(ui.route) && !f01Ready()) {
    const title = { family: '家內教案', tasks: '我的驗收任務', 'admin-review': '本期驗收管理' }[ui.route];
    $('main').innerHTML = pageHead(title, state.term) + '<div class="banner locked"><b>本期時程尚未設定完成</b><p>上傳、送件與驗收暫不開放。成員、驗收標準、設定時程與教案檢索仍可使用。</p></div>';
  } else f01Base.renderMain();
  const heading = $('main').querySelector('.ph');
  if (heading) heading.insertAdjacentHTML('afterend', f01Coach());
  else $('main').insertAdjacentHTML('afterbegin', f01Coach());
  $('main').insertAdjacentHTML('beforeend', f01DemoPanel()); if (wasOpen) $('f01Demo').open = true;
};
f01DemoReset();
