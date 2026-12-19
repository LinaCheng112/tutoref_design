/* F01 working overlay. Master/source remain immutable. See CHANGE.md. */
const F01_FIELDS = [
  ['initialSubmit', '初驗送件截止'], ['initialReview', '初驗驗收截止'],
  ['finalSubmit', '總驗送件截止'], ['finalReview', '總驗驗收截止']
];
const F01_PHRASE = '新的一期我來啦！';
let f01Opening = null, f01ModalContext = null, f01WriteContext = null, f01Building = false;
let f01OldTerm = null;
let f01Now = () => Date.now(); // Browser/device clock, as explicitly chosen by Product.
let f01FocusOrigin = null;
const f01Base = {
  renderMain, renderProtobar, openModal, closeModal, confirmDialog, isArchived, setStage, defaultRoute,
  openUpload, confirmUpload, saveEdit, openSubmitFamily, doSubmitFamily,
  openWorkspace, saveDraftWs, completeInitial, completeFinal, upsertRecord,
  openRevision, saveRevision, setFb, setFbReason, revFb, revPick, revDemo, revRemove,
  settings: ROUTES.settings, uploadSamples
};
function f01Ready() { return F01_FIELDS.every(([k]) => !!state.schedule?.[k]); }
function f01Time(v) { return new Date(v).getTime(); }
function f01Timezone() { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || 'Asia/Taipei'; } catch (_) { return 'Asia/Taipei'; } }
function f01Gate(kind, round = activeRound()) {
  if (!f01Ready()) return '本期時程尚未設定完成。';
  const key = (round === '初驗' ? 'initial' : 'final') + (kind === 'review' ? 'Review' : 'Submit');
  if (f01Now() >= f01Time(state.schedule[key])) return `${round}${kind === 'review' ? '驗收' : '送件'}已截止，目前不能${kind === 'review' ? '儲存或送出驗收' : '上傳、換檔或送件'}。`;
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
  return currentLessons().some(l => {
    if (scopeOf(l, '初驗') !== 'included') return false;
    if (!publishedResult(l, '初驗')) return true;
    return scopeOf(l, '總驗') === 'included' && !publishedResult(l, '總驗');
  });
}
function f01ScheduleHtml() {
  const can = has('教案組長'), ready = f01Ready();
  const header = `<div class="card-head"><div><div class="ct">本期時程</div><p class="small muted f01-caption">${state.term}・${esc(f01Timezone())}</p></div>${chip(ready ? '已設定' : '尚未完成', ready ? 'done' : 'idle')}</div>`;
  if (!can) return `<section class="card" id="f01ScheduleCard">${header}<p>由本期教案組長設定。</p><dl class="kv">${F01_FIELDS.map(([k,label]) => `<dt>${label}</dt><dd>${state.schedule?.[k] ? esc(state.schedule[k].replace('T',' ')) : '<span class="muted">尚未設定</span>'}</dd>`).join('')}</dl></section>`;
  return `<section class="card" id="f01ScheduleCard">${header}
    <div class="f01-rounds">${['初驗','總驗'].map((round,i) => `<fieldset class="f01-round"><legend>${round}</legend>${F01_FIELDS.slice(i*2,i*2+2).map(([k,label],j) => `<label class="f01-date"><span class="flabel">${label}<span class="small muted">（必填）</span></span><input class="ctl full" type="datetime-local" id="f01_${k}" value="${esc(state.schedule?.[k] || '')}" oninput="f01ScheduleProgress()"></label>`).join('')}</fieldset>`).join('')}</div>
    <p class="f01-form-status" id="f01ScheduleProgress" role="status"></p>
    <p class="field-error" id="f01ScheduleError" role="alert"></p><div class="f01-save-row"><button class="btn primary" onclick="f01SaveSchedule()">儲存時程</button></div>
    </section>`;
}
function f01ScheduleProgress() {
  if (!$('f01ScheduleProgress')) return;
  const values = F01_FIELDS.map(([k]) => $('f01_' + k).value);
  const changed = F01_FIELDS.some(([k],i) => values[i] !== (state.schedule?.[k] || ''));
  $('f01ScheduleProgress').textContent = changed ? '尚未儲存' : '';
  F01_FIELDS.forEach(([k]) => $('f01_' + k).removeAttribute('aria-invalid'));
  $('f01ScheduleError').textContent = '';
}
ROUTES.settings = function () {
  const m = me();
  return pageHead('設定', `目前期別：${state.term}`) + `<section class="card"><div class="ct">基本資訊</div><dl class="kv"><dt>名稱</dt><dd>${esc(m.name)}</dd><dt>身分</dt><dd>${m.admin ? '管理帳號（可開期）' : [...m.roles].join('、') || '尚無本期身分'}</dd><dt>現行期</dt><dd><strong id="f01ActiveTerm">${state.term}</strong></dd></dl></section>` +
    (m.admin || has('教案組長') ? f01ScheduleHtml() : '') +
    (m.admin ? `<section class="card"><div class="ct" style="margin-bottom:12px">期別管理</div><button class="btn danger" onclick="openNewTerm()">開始新的一期</button></section>` : '');
};
function f01SaveSchedule() {
  const ctx = f01Context();
  if (!has('教案組長') || !f01Check(ctx)) { toast('只有本期教案組長可以設定時程。'); return; }
  const d = Object.fromEntries(F01_FIELDS.map(([k]) => [k, $('f01_' + k).value]));
  const missing = F01_FIELDS.filter(([k]) => !d[k]);
  if (missing.length) {
    missing.forEach(([k]) => {
      $('f01_' + k).setAttribute('aria-invalid','true');
      $('f01_' + k).setAttribute('aria-describedby','f01ScheduleError');
    });
    $('f01ScheduleError').textContent = '請填寫四個截止時間後再儲存。';
    $('f01_' + missing[0][0]).focus(); return;
  }
  const invalid = F01_FIELDS.find(([k]) => !Number.isFinite(f01Time(d[k])));
  const reversed = F01_FIELDS.find(([k], i) => i > 0 && f01Time(d[k]) <= f01Time(d[F01_FIELDS[i - 1][0]]));
  if (invalid || reversed) {
    const [key,label] = invalid || reversed;
    const input = $('f01_' + key); input.setAttribute('aria-invalid','true'); input.setAttribute('aria-describedby','f01ScheduleError');
    $('f01ScheduleError').textContent = invalid ? `${label}：請填寫有效時間。` : `${label}須晚於前一項截止時間，請調整標示欄位。`;
    input.focus(); return;
  }
  const affected = () => {
    const now = f01Now();
    return f01Ready() ? F01_FIELDS.filter(([k]) => now < f01Time(state.schedule[k]) && now >= f01Time(d[k])).map(([,label]) => label.replace('截止','')) : [];
  };
  const save = (approved = []) => {
    if (!f01Check(ctx) || !has('教案組長')) return;
    const closing = affected();
    if (closing.some(label => !approved.includes(label))) { confirmSave(closing); return; }
    state.schedule = { ...d }; render(); toast('本期時程已儲存。');
  };
  const confirmSave = closing => confirmDialog({
    title: '儲存時程', body: `<p>儲存後，${closing.map(esc).join('、')}將立即截止。已保存資料會保留。</p>`,
    confirmLabel: '儲存變更', cancelLabel: '取消', danger: true,
    onConfirm: () => save(closing)
  });
  save();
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
    <div class="f01-cycle-target"><strong>${state.term} → ${next}</strong></div>
    <ul><li>全站立即切換；舊期停止修改、暫不顯示，資料仍保留。</li><li>成員需重新新增／匯入；驗收標準沿用。</li></ul>
    ${f01Pending() ? '<div class="banner active" id="f01PendingWarning"><b>本期仍有未完成驗收，仍可開期</b></div>' : ''}
    <p class="small muted">無法自行復原。開錯期須請後台工程師處理。</p>
    <label><span class="flabel">請輸入「新的一期我來啦！」以確認</span><input class="ctl full" id="ntConfirm" aria-describedby="ntErr" autocomplete="off" oninput="syncNewTerm()"></label><p id="ntErr" class="field-error" role="alert"></p></div>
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
  f01OldTerm = null; f01Opening = null;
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
renderProtobar = function () {
  f01Base.renderProtobar(); $('stageSel').closest('label').style.display = 'none';
};
renderMain = function () {
  if (!navAvailable(ui.route)) ui.route = defaultRoute();
  if (['family','tasks','admin-review'].includes(ui.route) && !f01Ready()) {
    const title = { family: '家內教案', tasks: '我的驗收任務', 'admin-review': '本期驗收管理' }[ui.route];
    $('main').innerHTML = pageHead(title, state.term) + '<div class="banner locked"><b>本期時程尚未設定完成</b><p>上傳、送件與驗收暫不開放。</p></div>';
  } else f01Base.renderMain();

};
f01DemoReset();
