/* ---------- ④ 結果與公告（F07／M3：單筆或批次鎖定、解鎖更正、更正公告、發布紀錄、初驗補驗） ---------- */
const canCorrect = (round, l) => isInit(round) && !isSubmitted(l, '總驗') && !(round === '初驗' && inR2(l));
function correctBlockedWhy(round, l) { if (!isInit(round)) return ''; if (round === '初驗' && inR2(l)) return '已進入初驗補驗'; if (isSubmitted(l, '總驗')) return '已送出總驗'; return ''; }
function resultsPage(round) {
  const arr = roundLessons(round), R = id => resultOf(round, id), init = isInit(round), pub = state.resultsPublished[round];
  const setVals = arr.filter(l => R(l.id).value && !R(l.id).confirmed), stale = arr.filter(l => R(l.id).stale && !R(l.id).confirmed);
  const locked = arr.filter(l => R(l.id).confirmed).length, allLocked = locked === arr.length;
  const unlocked = arr.filter(l => R(l.id).unlocked), pending = arr.filter(l => R(l.id).confirmed && R(l.id).pendingCorrection);
  const selectable = arr.filter(l => !R(l.id).confirmed).map(l => l.id);
  const cell = l => assignedNames(l, round).map((n, i) => { const r = recordOf(round, l.id, n); const upd = r?.updatedAt ? `<small class="active-t">${r.updatedAt} 修改過</small>` : ''; return init ? `<div class="rv-res"><span>驗收者 ${i + 1}・${esc(n)}</span><b>${fmt(r?.score)}</b>${chip(r?.band || '—', bandOf(r?.score, stdVersion(round, versionFor(l, round)).scoring)[1], 1)}${upd}</div>` : `<div class="rv-res"><span>驗收者 ${i + 1}・${esc(n)}</span>教案紙 ${chip(r?.plan || '—', r?.plan === '通過' ? 'done' : 'alert', 1)} 投影片 ${chip(r?.slides || '—', r?.slides === '未通過' ? 'alert' : r?.slides === '通過' ? 'done' : 'idle', 1)}${upd}</div>`; }).join('');
  const finalCell = l => {
    const res = R(l.id), times = state.resultLog[round].filter(e => e.id === l.id && e.type === 'unlock').length, why = res.confirmed ? correctBlockedWhy(round, l) : '';
    const status = res.confirmed ? (res.pendingCorrection ? chip('已更正・待通知', 'active', 1) : chip('已鎖定', 'done', 1)) : res.unlocked ? chip('更正中', 'active', 1) : res.stale ? chip('需重新確認', 'alert', 1) : res.value ? chip('待鎖定', 'active', 1) : '';
    const acts = [res.confirmed && canCorrect(round, l) ? `<button class="link small" onclick="openUnlock('${round}',${l.id})">解鎖更正</button>` : '', times ? `<button class="link small" onclick="openResultLog('${round}',${l.id})">已更正 ${times} 次</button>` : ''].filter(Boolean).join('<span class="muted">・</span>');
    return `<div class="row"><select class="ctl" aria-label="最終結果" ${res.confirmed ? 'disabled' : ''} onchange="setResultValue('${round}',${l.id},this.value);renderMain()"><option value="">未設定</option>${['通過', '補驗'].map(v => `<option ${res.value === v ? 'selected' : ''}>${v}</option>`).join('')}</select>${status}</div>${res.unlocked ? `<small class="muted">原結果：${res.unlocked.from}</small>` : ''}${res.stale && !res.confirmed ? '<small class="alert-t">驗收者在你設定後修改了驗收，請重新選一次</small>' : ''}${acts ? `<small>${acts}</small>` : ''}${why ? `<small class="muted">${why}，不能更正</small>` : ''}`;
  };
  let pubBox;
  if (pub) {
    pubBox = `<div class="banner done"><b>${round}結果已公告</b><p>公告於 ${state.publishedAt[round + '結果'] || ''}。撰寫者與家長看得到「通過／補驗」與回饋；分數與驗收者姓名不公開。${round === '總驗' ? '通過的教案已收錄到教案檢索。' : ''}</p></div>`;
    if (unlocked.length) pubBox += `<div class="banner active"><b>${unlocked.length} 份更正中</b></div>`;
    else if (pending.length) pubBox += `<div class="banner active"><b>${pending.length} 份結果已更正，尚未通知</b><button class="btn primary sm" style="margin-top:8px" onclick="openCorrectionPublish('${round}')">發布更正公告（${pending.length} 份）</button></div>`;
    if (round === '初驗') pubBox += remedialBox(unlocked.length + pending.length > 0);
  } else pubBox = allLocked ? `<div class="banner active"><b>全部結果已鎖定，可以公告</b><p>公告後撰寫者與家長才看得到結果${round === '初驗' ? '與回饋，撰寫者接著處理回饋並上傳總驗修改版' : ''}。</p><button class="btn primary sm" style="margin-top:8px" onclick="openAnnEditor('${round}','result')">發布${round}結果公告</button></div>` : `<div class="banner info"><b>設定每份教案的最終結果</b><p>全部結果鎖定後才能公告。</p></div>`;
  const pubs = state.publications[round];
  const pubLog = pubs.length ? `<div class="card" style="margin-top:16px;padding:0;overflow:hidden"><div class="card-head" style="padding:16px 18px 0"><div><div class="ct">發布紀錄</div></div></div><div class="tbl flat" style="border-width:1px 0 0;border-radius:0;margin-top:12px"><table><thead><tr><th>時間</th><th>類型</th><th>內容</th><th>發布者</th><th>Email 寄送</th></tr></thead><tbody>${pubs.map(p => { const a = state.announcements.find(x => x.id === p.annId), d = a?.delivery; return `<tr><td>${p.at}</td><td>${chip(p.kind, p.kind === '首次發布' ? 'done' : 'info', 1)}</td><td>${p.kind === '首次發布' ? `${p.count} 份結果` : p.items.map(i => `${esc(lessonById(i.id).title)}：${i.from} → ${i.to}`).join('<br>')}</td><td>${esc(p.by)}</td><td>${d ? `成功 ${d.sent.length}・<span class="${d.failed.length ? 'alert-t' : ''}">失敗 ${d.failed.length}</span>` : '—'}${a ? ` <button class="link small" onclick="openAnnFromPub(${a.id})">查看公告</button>` : ''}</td></tr>`; }).join('')}</tbody></table></div></div>` : '';
  return `${pubBox}<div class="toolbar"><span class="small muted">${arr.length} 份・${locked} 份已鎖定${stale.length ? `・<span class="alert-t">${stale.length} 份需重新確認</span>` : ''}</span><span style="flex:1"></span><button class="btn primary" onclick="lockResults('${round}')" ${setVals.length ? '' : 'disabled'}>確認並鎖定結果${setVals.length ? `（${setVals.length}）` : ''}</button></div>${selectable.length && ui.selResults.size ? `<div class="row between selbar"><span><b>已選 ${ui.selResults.size} 份</b></span><span class="row"><select class="ctl" id="batchResult" ${ui.selResults.size ? '' : 'disabled'}><option value="">選擇最終結果</option><option>通過</option><option>補驗</option></select><button class="btn primary sm" ${ui.selResults.size ? '' : 'disabled'} onclick="batchResult('${round}')">套用</button><button class="btn sm" ${ui.selResults.size ? '' : 'disabled'} onclick="lockResults('${round}',[...ui.selResults])">鎖定所選</button></span></div>` : ''}<div class="tbl"><table><thead><tr><th class="cb">${headCheck(selectable, ui.selResults, 'toggleAllResults')}</th><th>教案</th><th>各驗收者結果</th>${init ? '<th>平均加權分數</th><th>系統篩選</th>' : '<th>初驗回饋處理</th>'}<th>最終結果</th></tr></thead><tbody>${arr.map(l => { const std = stdVersion(round, versionFor(l, round)), avg = init ? avgInitial(l, round) : null, [band, kind] = avg == null ? ['—', 'idle'] : bandOf(avg, std.scoring), fb = feedbackOf(l.id).filter(f => !f.comment), fbDone = fb.filter(f => f.status !== '待處理').length; return `<tr class="${R(l.id).stale && !R(l.id).confirmed ? 'row-issue' : ''}"><td class="cb"><input type="checkbox" ${ui.selResults.has(l.id) ? 'checked' : ''} ${selectable.includes(l.id) ? '' : 'disabled'} onchange="this.checked?ui.selResults.add(${l.id}):ui.selResults.delete(${l.id});renderMain()" aria-label="選取 ${esc(l.title)}"></td><td><b>${esc(l.title)}</b><small>${l.family}・${esc(l.category)}</small></td><td>${cell(l)}</td>${init ? `<td><b>${fmt(avg)}</b></td><td>${avg == null ? '—' : chip(band, kind, 1)}</td>` : `<td>${fb.length ? chip(`${fbDone}/${fb.length}`, fbDone < fb.length ? 'active' : 'done', 1) : '<span class="small muted">—</span>'}</td>`}<td>${finalCell(l)}</td></tr>`; }).join('')}</tbody></table></div>${pubLog}`;
}
function batchResult(round) {
  if (!isManager()) return;
  const v = $('batchResult').value; if (!v) { toast('請先選擇最終結果'); return; }
  const ok = [...ui.selResults].map(lessonById).filter(l => !resultOf(round, l.id).confirmed);
  confirmDialog({ title: `將 ${ok.length} 份教案的${round}結果設為「${v}」？`, body: `<p class="small muted" style="margin-top:0">${ok.map(l => esc(l.title)).join('、')}</p><p class="small">設定後仍可修改；按「確認並鎖定結果」後才會鎖定。</p>`, confirmLabel: '套用', onConfirm: () => { if (!isManager()) return; ok.forEach(l => setResultValue(round, l.id, v)); ui.selResults.clear(); renderMain(); toast(`已設定 ${ok.length} 份為「${v}」`); } });
}
/* ids 有值＝鎖定所選；任一份不合法就整批不鎖定（M3-T2） */
function lockResults(round, ids) {
  if (!isManager()) return;
  const pool = ids ? ids.map(lessonById).filter(l => !resultOf(round, l.id).confirmed) : roundLessons(round).filter(l => resultOf(round, l.id).value && !resultOf(round, l.id).confirmed);
  const bad = pool.map(l => ({ l, why: !resultOf(round, l.id).value ? '尚未設定結果' : resultOf(round, l.id).stale ? '需重新確認' : '' })).filter(x => x.why);
  if (ids && bad.length) { confirmDialog({ title: `${bad.length} 份結果需要重新確認`, body: `<ul style="margin-top:0">${bad.map(x => `<li><b>${esc(x.l.title)}</b>：${x.why}</li>`).join('')}</ul>`, confirmLabel: '回去處理', cancelLabel: null }); return; }
  if (bad.length) { confirmDialog({ title: `${bad.length} 份結果需要重新確認`, body: `<p style="margin-top:0">驗收者在你設定結果後修改了驗收：</p><ul>${bad.map(x => `<li><b>${esc(x.l.title)}</b></li>`).join('')}</ul><p class="small muted">請看過新的驗收內容後，在「最終結果」重新選一次，再鎖定。</p>`, confirmLabel: '回去確認', cancelLabel: null }); return; }
  if (!pool.length) return;
  const pass = pool.filter(l => resultOf(round, l.id).value === '通過').length;
  confirmDialog({ title: `確認並鎖定 ${pool.length} 份${round}結果？`, body: `<div class="banner alert" style="margin-top:0">${isInit(round) ? '' : '<b>鎖定後就不能再修改</b>'}<p>通過 ${pass} 份、補驗 ${pool.length - pass} 份。驗收者也不能再修改這些教案的驗收。</p></div><p class="small muted">鎖定不等於公開：撰寫者與家長要等你發布結果公告後才看得到。</p>`, confirmLabel: ids ? '鎖定所選' : '確認並鎖定結果', onConfirm: () => { if (!isManager()) return; pool.forEach(l => applyLock(round, l.id)); if (ids) ui.selResults.clear(); renderMain(); toast(`已鎖定 ${pool.length} 份${round}結果`); } });
}
function applyLock(round, id) {
  if (!isManager()) return;
  const r = state.results[round][id]; r.confirmed = true; r.reviewLocked = true; r.stale = false;
  if (r.unlocked) { state.resultLog[round].push({ id, type: 'relock', at: stamp(), by: me().name, from: r.unlocked.from, to: r.value }); r.pendingCorrection = !!state.resultsPublished[round] && !!r.publicValue && r.publicValue !== r.value; delete r.unlocked; }
}
/* M3-T4：解鎖需理由，留下原值、新值與理由；只解鎖組長的最終結果，不開放驗收者修改 */
function openUnlock(round, id) {
  if (!isManager()) return;
  const l = lessonById(id), r = resultOf(round, id);
  if (!l || !r.confirmed || !canCorrect(round, l)) return;
  const shown = state.resultsPublished[round] && r.publicValue;
  window._unlockReason = '';
  confirmDialog({
    sub: `${state.term}・${round}`, title: `解鎖『${esc(l.title)}』的${round}結果？`,
    body: `<p style="margin-top:0">解鎖後可以修改最終結果，改完要重新鎖定。</p>${shown ? '<div class="banner info"><p style="margin:0">這份結果已公告；發布更正公告前，撰寫者與家長仍看到原結果。</p></div>' : ''}<dl class="kv" style="margin-bottom:14px"><dt>目前結果</dt><dd>${r.value}</dd></dl><label><span class="flabel">更正理由（必填，會留在更正紀錄）</span><textarea class="ctl full" id="unlockReason" rows="3" oninput="window._unlockReason=this.value;$('confirmGo').disabled=!this.value.trim()"></textarea></label>`,
    confirmLabel: '解鎖',
    onConfirm: () => { if (!isManager()) return;
      const reason = (window._unlockReason || '').trim(); if (!reason) return;
      const res = state.results[round][id]; res.confirmed = false; res.unlocked = { from: res.value, reason, at: stamp(), by: me().name };
      state.resultLog[round].push({ id, type: 'unlock', at: stamp(), by: me().name, from: res.value, reason });
      renderMain(); toast(`已解鎖「${l.title}」，改完請重新鎖定`);
    }
  });
  $('confirmGo').disabled = true;
}
function openResultLog(round, id) {
  if (!isManager()) return;
  const l = lessonById(id), log = state.resultLog[round].filter(e => e.id === id);
  const act = { unlock: '解鎖', relock: '重新鎖定', notify: '發布更正公告' }, val = e => e.type === 'unlock' ? `原為 ${e.from}` : e.from === e.to ? `維持 ${e.to}` : `${e.from} → ${e.to}`;
  openDrawer(`<div class="dh"><div><small>${state.term}・${round}</small><b>「${esc(l.title)}」更正紀錄</b></div><button class="x" onclick="closeDrawer()" aria-label="關閉">×</button></div><div class="db"><div class="tbl flat"><table><thead><tr><th>時間</th><th>操作人</th><th>動作</th><th>結果</th><th>更正理由</th></tr></thead><tbody>${log.map(e => `<tr><td>${e.at}</td><td>${esc(e.by)}</td><td>${act[e.type]}</td><td>${val(e)}</td><td>${e.reason ? esc(e.reason) : '<span class="muted">—</span>'}</td></tr>`).join('')}</tbody></table></div></div>`);
}
function correctionRecipients(ls) {
  const names = new Set();
  ls.forEach(l => { names.add(l.author); state.members.filter(m => !m.left && activeIds(m).some(i => i.family === l.family && i.roles.includes('家長'))).forEach(m => names.add(m.name)); });
  return [...names].filter(n => memberByName(n));
}
/* 更正公告：只寄給被更正教案的撰寫者與該家家長；更正理由不寫進公告 */
function openCorrectionPublish(round) {
  if (!isManager()) return;
  const ls = roundLessons(round).filter(l => resultOf(round, l.id).confirmed && resultOf(round, l.id).pendingCorrection);
  if (!ls.length) return;
  const items = ls.map(l => ({ id: l.id, from: resultOf(round, l.id).publicValue, to: resultOf(round, l.id).value }));
  const title = `${state.term}${round}結果更正`, body = `教案組更正了以下教案的${round}結果：\n${items.map(i => `〈${lessonById(i.id).title}〉${i.from} → ${i.to}`).join('\n')}\n如有疑問，請聯絡教案組。`, rc = correctionRecipients(ls);
  confirmDialog({
    sub: `${state.term}・${round}`, title: `發布更正公告給 ${rc.length} 位？`, size: '',
    body: `<div class="flabel" style="margin-top:0">公告內容</div><div class="card" style="margin:0 0 14px;padding:12px 14px"><b>${esc(title)}</b><div class="small" style="white-space:pre-line;margin-top:6px">${esc(body)}</div></div><dl class="kv"><dt>對象</dt><dd>${rc.map(esc).join('、')}</dd><dt>通知方式</dt><dd>站內公告與 Email</dd></dl>`,
    confirmLabel: '發布更正公告',
    onConfirm: () => { if (!isManager()) return;
      const annId = state.nextAnnouncementId;
      pushAnnouncement({ title, body, audience: { roles: [], families: [], members: rc }, action: { type: 'result', round }, delivery: makeDelivery(rc) });
      items.forEach(i => { const r = state.results[round][i.id]; r.publicValue = r.value; r.pendingCorrection = false; state.resultLog[round].push({ id: i.id, type: 'notify', at: stamp(), by: me().name, from: i.from, to: i.to }); });
      state.publications[round].push({ kind: '更正發布', at: stamp(), by: me().name, annId, items });
      renderMain(); toast(`更正公告已發布給 ${rc.length} 位`);
    }
  });
}
/* M3 Workflow 4–5：初驗公告為「補驗」的教案進入新的一輪初驗；第 1 輪的快照、評分、結果、公告不變 */
const remedialCandidates = (source='初驗') => roundLessons(source).filter(l=>{
  const r=resultOf(source,l.id);return state.resultsPublished[source]&&r.confirmed&&!r.pendingCorrection&&r.publicValue==='補驗'&&latestInit(l)===source&&!isSubmitted(l,'總驗');
});
function remedialBox(source='初驗') {
  const c=remedialCandidates(source),target=f07TargetRound();
  const child=[...remedialRounds()].reverse().find(x=>Object.values(x.sources||{}).includes(source));
  const action=c.length?`<button class="btn primary sm" onclick="openRemedial('${source}')">${target?'加入初驗補驗':'開啟初驗補驗'}（${c.length} 份）</button>`:'';
  const view=child?`<button class="btn sm" onclick="ui.adminTab='${child.round}';ui.roundStep['${child.round}']=null;renderMain()">前往初驗補驗</button>`:'';
  return action||view?`<div class="banner info">${action}${view}</div>`:'';
}
function openRemedial(source='初驗') {
  if(!isManager())return;if(typeof source!=='string')source='初驗';
  const ls=remedialCandidates(source);if(!ls.length)return;const adding=!!f07TargetRound();
  confirmDialog({sub:`${state.term}・${source}`,title:adding?`把 ${ls.length} 份教案加入初驗補驗？`:`為 ${ls.length} 份教案開啟初驗補驗？`,
    body:`<p style="margin-top:0">這些教案會進入新的一輪初驗，重新送件、分配與驗收；第 1 輪的結果與公告不會變動。</p><ul>${ls.map(l=>`<li><b>${esc(l.title)}</b>・${l.family}家・${esc(l.author)}</li>`).join('')}</ul>`,
    confirmLabel:adding?'加入初驗補驗':'開啟初驗補驗',onConfirm:()=>{
      if(!isManager())return;const eligible=new Set(remedialCandidates(source).map(l=>l.id));const ids=ls.map(l=>l.id).filter(id=>eligible.has(id));if(!ids.length)return;
      const target=f07TargetRound()||f07NewRound();
      ids.forEach(id=>{if(!target.ids.includes(id)){target.ids.push(id);target.sources[id]=source;}});
      ui.adminTab=target.round;ui.roundStep[target.round]=null;renderMain();
    }});
}
