"""Click through the F07 flows in a real browser and save screenshots."""
import sys, os, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, '..', 'prototype.html')
shots = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'screenshots')
os.makedirs(shots, exist_ok=True)
checks = []
print("依 DEC-F07-01／02 的本機行為檢查；不代表 dev 或後端驗收。")


def ok(name, cond, detail=''):
    checks.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (f'  [{detail}]' if detail and not cond else ''))


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1440, 'height': 960})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.path.abspath(path))
    pg.evaluate("f01Now = () => new Date('2027-01-12T12:00').getTime()")
    ev = pg.evaluate

    def persona(k):
        pg.select_option('#personaSel', k); pg.wait_for_timeout(150)

    def stage(k):
        pg.evaluate('(stage) => f07SetStage(stage)', k); pg.wait_for_timeout(250)

    def shot(name):
        pg.screenshot(path=f'{shots}/{name}.png', full_page=False)

    def main_text():
        return pg.inner_text('#main')

    def confirm_text():
        return pg.inner_text('#confirmBox')

    def row(title):
        return pg.locator('#main tr', has_text=title).first

    # ---------- 1. 批次鎖定：任一份不合法就整批不鎖定 ----------
    stage('confirm'); persona('leader')
    ev("go('admin-review', { adminTab: '初驗' }); ui.roundStep['初驗'] = 'results'; render();")
    before = ev("roundLessons('初驗').filter(l => resultOf('初驗', l.id).confirmed).length")
    for t in ['空氣的力量']:  # 需重新確認
        row(t).locator('input[type=checkbox]').check()
    row('網路世界放大鏡').locator('input[type=checkbox]').check()
    pg.click('button:has-text("鎖定所選")'); pg.wait_for_timeout(150)
    txt = confirm_text()
    ok('批次鎖定遇到需重新確認的教案會整批擋下', '結果需要重新確認' in txt and '需重新確認' in txt, txt[:200])
    shot('01-batch-lock-blocked')
    pg.click('#confirmGo')
    ok('整批都沒有鎖定', ev("roundLessons('初驗').filter(l => resultOf('初驗', l.id).confirmed).length") == before)
    # 只選合法的兩份 → 鎖定所選成功
    row('空氣的力量').locator('input[type=checkbox]').uncheck()
    row('電光的秘密').locator('input[type=checkbox]').check()
    pg.click('button:has-text("鎖定所選")'); pg.wait_for_timeout(150)
    ok('初驗鎖定確認不誤稱管理者永遠不能修改', '鎖定後就不能再修改' not in confirm_text() and '驗收者也不能再修改' in confirm_text())
    pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('只鎖定所選的 2 份', ev("[1,3].every(id => resultOf('初驗', id).confirmed) && !resultOf('初驗', 2).confirmed"))
    shot('02-lock-selected-done')

    # ---------- 2. 公告後解鎖更正 → 更正公告 ----------
    stage('result'); persona('leader')
    ev("go('admin-review', { adminTab: '初驗' }); ui.roundStep['初驗'] = 'results'; render();")
    shot('03-results-published')
    ok('公告後出現開啟初驗補驗', '開啟初驗補驗（2 份）' in main_text())
    ok('有發布紀錄', '發布紀錄' in main_text() and '首次發布' in main_text())
    row('空氣的力量').locator('button:has-text("解鎖更正")').click(); pg.wait_for_timeout(150)
    t = confirm_text()
    ok('解鎖視窗使用核准文案', '解鎖『空氣的力量』的初驗結果？' in t and '解鎖後可以修改最終結果，改完要重新鎖定。' in t and '這份結果已公告；發布更正公告前，撰寫者與家長仍看到原結果。' in t and '更正理由（必填，會留在更正紀錄）' in t, t[:300])
    ok('沒填理由不能解鎖', pg.is_disabled('#confirmGo'))
    shot('04-unlock-dialog')
    pg.fill('#unlockReason', '批次套用時選錯，驗收者 2 的評分有誤')
    ok('填理由後可以解鎖', not pg.is_disabled('#confirmGo'))
    pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('解鎖後顯示更正中與原結果', '更正中' in row('空氣的力量').inner_text() and '原結果：通過' in row('空氣的力量').inner_text())
    ok('個別更正不阻擋其他穩定補驗教案', not pg.is_disabled('button:has-text("開啟初驗補驗")') and ev("remedialCandidates().map(l=>l.id)")==[3,8])
    ok('驗收者仍不能修改（工作區保持鎖定）', ev("wsLocked('初驗', 2)"))
    # 撰寫者在更正公告前仍看到原結果
    ok('撰寫者仍看到原結果（通過）', ev("publishedResult(lessonById(2), '初驗')") == '通過')
    row('空氣的力量').locator('select').select_option('補驗'); pg.wait_for_timeout(150)
    row('空氣的力量').locator('input[type=checkbox]').check()
    pg.click('button:has-text("鎖定所選")'); pg.wait_for_timeout(150); pg.click('#confirmGo'); pg.wait_for_timeout(150)
    mt = main_text()
    ok('重新鎖定後提示發布更正公告', '1 份結果已更正，尚未通知' in mt and '發布更正公告（1 份）' in mt)
    ok('列上顯示已更正 1 次', '已更正 1 次' in row('空氣的力量').inner_text())
    shot('05-pending-correction')
    pg.click('button:has-text("發布更正公告（1 份）")'); pg.wait_for_timeout(150)
    t = confirm_text()
    ok('更正公告內容符合確認的格式', '27 冬初驗結果更正' in t and '〈空氣的力量〉通過 → 補驗' in t and '如有疑問，請聯絡教案組。' in t, t[:300])
    ok('更正公告不含理由', '評分有誤' not in t)
    ok('對象只有撰寫者與該家家長', '撰寫者小美' in t and '電光家長' in t and '陳怡君' not in t, t)
    shot('06-correction-publish')
    pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('撰寫者改看到新結果', ev("publishedResult(lessonById(2), '初驗')") == '補驗')
    ok('發布紀錄多一筆更正發布', '更正發布' in main_text() and '空氣的力量：通過 → 補驗' in main_text())
    ok('更正後多 1 份補驗候選', '開啟初驗補驗（3 份）' in main_text())
    row('空氣的力量').locator('button:has-text("已更正 1 次")').click(); pg.wait_for_timeout(150)
    dt = pg.inner_text('#drawerBox')
    ok('更正紀錄有解鎖、重新鎖定、發布更正公告', all(k in dt for k in ['解鎖', '重新鎖定', '發布更正公告', '通過 → 補驗', '評分有誤']), dt)
    shot('07-result-log')
    ev("closeDrawer()")
    persona('writer')
    ev("go('ann')")
    at = main_text()
    ok('撰寫者收到更正公告', '27 冬初驗結果更正' in at)
    persona('reviewer')
    ev("go('ann')")
    ok('無關成員收不到更正公告', '結果更正' not in main_text())

    # ---------- 3. 寄送失敗與重試 ----------
    persona('admin'); ev("go('ann'); state.announcements.forEach(a => ui.annExpanded.add(a.id)); render();")
    at = main_text()
    ok('公告列表標出寄送失敗', 'Email 失敗 2 位' in at)
    ok('公告詳情列出失敗原因', '收件信箱已滿，對方伺服器退回' in at and '找不到這個 Email 地址' in at and '已成功的不會重寄。' in at)
    shot('08-delivery-failed')
    pg.locator('button:has-text("重試失敗的 2 位")').first.click(); pg.wait_for_timeout(150)
    ok('重試後失敗歸零且留下重試紀錄', '已重試' in main_text())
    shot('09-delivery-retried')
    persona('writer'); ev("go('ann'); state.announcements.forEach(a => ui.annExpanded.add(a.id)); render();")
    ok('非管理者看不到寄送狀態', 'Email 寄送' not in main_text())

    # ---------- 4. 開啟初驗補驗 → 送件 → 分配 → 驗收 → 公告 → 補送總驗 ----------
    stage('result'); persona('leader')
    ev("go('admin-review', { adminTab: '初驗' }); ui.roundStep['初驗'] = 'results'; render();")
    pg.click('button:has-text("開啟初驗補驗（2 份）")'); pg.wait_for_timeout(150)
    t = confirm_text()
    ok('開啟補驗視窗使用核准文案', '為 2 份教案開啟初驗補驗？' in t and '這些教案會進入新的一輪初驗，重新送件、分配與驗收；第 1 輪的結果與公告不會變動。' in t, t)
    shot('10-open-remedial')
    r1_before = ev("JSON.stringify([state.results['初驗'], state.records['初驗'], state.feedback[3]])")
    pg.click('#confirmGo'); pg.wait_for_timeout(200)
    ok('開啟後切到初驗補驗分頁', ev("ui.adminTab") == '初驗補驗' and '初驗補驗' in pg.inner_text('.tabs'))
    shot('11-remedial-tab')
    # 家長：只看到補驗的教案並送出
    persona('parent'); ev("go('family', { familyRound: '初驗補驗' })")
    ft = main_text()
    ok('家長的初驗補驗分頁只列補驗教案', '電光的秘密' in ft and '網路世界放大鏡' not in ft, ft[:400])
    shot('12-parent-remedial')
    ev("go('family', { familyRound: '總驗' })")
    ok('總驗分頁顯示補驗教案的狀態', '初驗補驗中' in main_text())
    ev("go('family', { familyRound: '初驗補驗' })")
    pg.click('button:has-text("送出電光家初驗補驗")'); pg.wait_for_timeout(150); pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('電光家送出初驗補驗', ev("isSubmitted(lessonById(3), '初驗補驗')"))
    persona('parent-reviewer'); ev("ui.familyView='利稻'; go('family', { familyRound: '初驗補驗' })")
    pg.click('button:has-text("送出利稻家初驗補驗")'); pg.wait_for_timeout(150); pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('利稻家送出初驗補驗', ev("isSubmitted(lessonById(8), '初驗補驗')"))
    # 補驗進行中，電光家先送出總驗（同時進行）
    ev("familyLessons('電光').filter(l => finalEligible(l) && !revComplete(l)).forEach(l => demoRevision(l.id, ['plan', 'slides']))")
    persona('parent'); ev("go('family', { familyRound: '總驗' })")
    pg.click('button:has-text("送出電光家總驗")'); pg.wait_for_timeout(150)
    ct = confirm_text()
    ok('電光家先送出總驗時不含補驗中的教案', '電光的秘密' not in ct, ct[:300])
    pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('第一次送出總驗', ev("!!submission('總驗','電光') && !isSubmitted(lessonById(3),'總驗')"))
    # 組長：分配、發布
    persona('leader'); ev("go('admin-review', { adminTab: '初驗補驗' }); ui.roundStep['初驗補驗'] = 'assign'; render();")
    pg.click('button:has-text("開始分配")'); pg.wait_for_timeout(150)
    pg.click('button:has-text("自動分配")'); pg.wait_for_timeout(150)
    pg.click('button:has-text("儲存分配")'); pg.wait_for_timeout(150)
    if pg.locator('#confirmGo').is_visible(): pg.click('#confirmGo'); pg.wait_for_timeout(150)
    pg.click('#main button:text-is("發布驗收任務")'); pg.wait_for_timeout(200)
    ok('發布任務的公告輪次是初驗補驗', '初驗補驗' in pg.inner_text('#modalBox'))
    pg.click('#modalBox button:has-text("發布公告")'); pg.wait_for_timeout(200)
    ok('初驗補驗任務已開放', ev("state.assignPublished['初驗補驗']"))
    names = ev("assignedNames(lessonById(3), '初驗補驗')")
    # 驗收者：在我的驗收任務的初驗補驗分頁完成
    who = {'驗收者一': 'reviewer', '陳怡君': 'writer-reviewer', '林小明': 'parent-reviewer'}
    k = next((n for n in names if n in who), None)
    if k:
        persona(who[k]); ev("go('tasks', { taskRound: '初驗補驗' })")
        shot('13-reviewer-remedial-tasks')
        row('電光的秘密').locator('button').last.click(); pg.wait_for_timeout(200)
        ok('工作區標示初驗補驗', '初驗補驗' in pg.inner_text('#modalBox'))
        pg.locator('#rvForm input[data-item]').first.check()
        pg.locator('#rvForm textarea[data-note]').first.fill('目標仍不夠具體')
        pg.click('#modalBox button:has-text("完成初驗補驗")'); pg.wait_for_timeout(150); pg.click('#confirmGo'); pg.wait_for_timeout(150)
        ok('補驗輪紀錄存在補驗輪，不寫回第 1 輪', ev(f"!!recordOf('初驗補驗', 3, '{k}')?.submitted") and ev("JSON.stringify([state.results['初驗'], state.records['初驗'], state.feedback[3]])") == r1_before)
    else:
        ok('補驗輪有可切換的示範驗收者', False, str(names))
    persona('leader'); ev("go('admin-review', { adminTab: '初驗補驗' }); ui.roundStep['初驗補驗'] = 'progress'; render();")
    ev("simulateOthers('初驗補驗')"); pg.wait_for_timeout(150)
    if pg.locator('#confirmGo').is_visible(): pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ev("ui.roundStep['初驗補驗'] = 'results'; render();")
    row('電光的秘密').locator('select').select_option('通過'); pg.wait_for_timeout(100)
    row('我的家鄉地圖').locator('select').select_option('補驗'); pg.wait_for_timeout(100)
    pg.click('button:has-text("確認並鎖定結果")'); pg.wait_for_timeout(150); pg.click('#confirmGo'); pg.wait_for_timeout(150)
    pg.click('button:has-text("發布初驗補驗結果公告")'); pg.wait_for_timeout(200)
    mb = ev("ann.body")
    ok('補驗結果公告不自動帶入未核准說明文案', mb == '', mb[:400])
    pg.fill('#annBody', '本機測試用公告，不是真實通知。')
    ok('補驗結果公告只寄受影響作者與家長', sorted(ev("annRecipients().map(m=>m.name)")) == sorted(ev("correctionRecipients(roundLessons(R2))")) and '撰寫者小美' not in ev("annRecipients().map(m=>m.name)"))
    pg.click('#modalBox button:has-text("發布公告")'); pg.wait_for_timeout(200)
    ok('補驗輪結果已公告', ev("state.resultsPublished['初驗補驗']"))
    ok('第 1 輪結果仍是補驗、公告不變', ev("publishedResult(lessonById(3), '初驗')") == '補驗')
    ok('電光的秘密取得總驗資格', ev("finalEligible(lessonById(3))") and not ev("finalEligible(lessonById(8))"))
    shot('14-remedial-results-published')
    # 撰寫者陳怡君：上傳總驗修改版；家長：補送總驗
    persona('writer-reviewer'); ev("go('tasks', { taskRound: '初驗補驗' })")
    ok('撰寫者在初驗補驗分頁看到結果', '通過' in row('電光的秘密').inner_text())
    ev("openRevision(3)"); pg.wait_for_timeout(150)
    ok('修改版視窗列出補驗輪的回饋', '目標仍不夠具體' in pg.inner_text('#modalBox'), pg.inner_text('#modalBox')[:300])
    ev("closeModal()")
    ev("demoRevision(3, ['plan', 'slides', 'ws'], '依補驗回饋重寫目標')")
    persona('parent'); ev("go('family', { familyRound: '總驗' })")
    ok('電光的秘密已可補送', '補送電光家總驗' in main_text() and '可補送 1 份' in main_text())
    ok('補送前的教案標示可補送', '可補送' in row('電光的秘密').inner_text(), row('電光的秘密').inner_text())
    shot('15-late-final-submit-bar')
    if not ev("isSubmitted(lessonById(3),'總驗')"):
        pg.click('button:has-text("補送電光家總驗")'); pg.wait_for_timeout(150)
        ok('補送確認視窗', '確認補送總驗' in confirm_text())
        pg.click('#confirmGo'); pg.wait_for_timeout(150)
    ok('電光的秘密補送進總驗', ev("isSubmitted(lessonById(3),'總驗')") and ev("submission('總驗','電光').added?.length") >= 1)
    persona('leader'); ev("go('admin-review', { adminTab: '總驗' }); ui.roundStep['總驗'] = 'submit'; render();")
    ok('送件頁顯示補送紀錄', '補送 1 份' in main_text())
    shot('16-final-submissions-late')

    # ---------- 5. 示範進度：總驗驗收中、總驗結果公布 ----------
    stage('final'); persona('parent'); ev("go('family', { familyRound: '總驗' })")
    ok('總驗驗收中：電光的秘密標示初驗補驗中', '初驗補驗中' in main_text())
    persona('leader'); ev("go('admin-review', { adminTab: 'overview' })")
    ok('總覽多一張初驗補驗卡', main_text().count('初驗補驗') >= 1)
    shot('17-overview-final-stage')
    stage('done'); persona('leader'); ev("go('admin-review', { adminTab: '總驗' }); ui.roundStep['總驗'] = 'results'; render();")
    ok('總驗結果包含補送的電光的秘密', '電光的秘密' in main_text())
    persona('parent-reviewer'); ev("ui.familyView='利稻'; go('family', { familyRound: '總驗' })")
    ok('我的家鄉地圖標示補驗未通過', '補驗未通過' in main_text())

    ok('沒有 JavaScript 錯誤', not errs, '; '.join(errs[:5]))
    b.close()

print(f"\n{sum(c[1] for c in checks)} / {len(checks)} passed")

if not checks or not all(c[1] for c in checks):
    raise SystemExit(1)
