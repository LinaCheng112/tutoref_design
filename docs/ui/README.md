# UI guidance

- [UIUX 入門小百科 HTML](uiux-wiki.html)：31 個詞條、31 組原創不佳／改善介面對照；每組說明任務、修改差異與適用邊界。
- [AI 精簡索引](../../skills/feature-refinement-mentor/references/uiux/index.md)：先找主題，再讀單篇 Markdown，不預載 HTML、JSON 或整本 PDF。
- [材料與選讀頁碼](uiux-wiki.sources.md)：Apple、Figma、Michael Filipiuk PDF 的使用範圍及限制。
- [百科詞條 JSON](uiux-wiki.entries.json)：編輯與生成來源，不是一般技能對話的預設載入檔。
- [元件清單與使用契約](components.md)
- [互動 patterns](patterns.md)
- [Critique guide](critique-guide.md)

這些文件約束資訊與行為，不嘗試取代現有設計系統。v15 prototype 顯示已採正式版色票、Noto Sans TC、浮動側欄、三種 dialog 與 drawer；在未比對程式元件前只記為 Baseline。

- [F01 設計審查與試用引導](F01-design-review.md)：本輪觀察、改善理由、取捨及三段試用任務。
- [F01 需求討論示範](../examples/F01-requirements-discussion.md)：從需求階段主動診斷、推薦與說明原因，最後才列決策問題。

百科採自訂繁中解釋與電商、訂單及表單示意，保留原文連結、來源種類、適用限制與查核日期。所有範例與候選文案不自動成為產品規則。教學在對話／文件進行；新增 prototype 說明文字須先取得具體文案與位置確認。

維護時先改 `uiux-wiki.entries.json`，在 repo 根目錄執行 `python3 docs/ui/build-uiux-wiki.py` 同步重建 HTML、精簡索引與 31 份 Markdown；示意元件由 `uiux_wiki_components.py` 生成。不要直接改生成檔。修改原則或來源時重新查核並更新日期。離線可讀，原文連結需連網；不需 npm 或伺服器。
