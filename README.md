# 童軍考驗準備站

靜態網站，首頁是各級進程準備入口。可直接使用 GitHub Pages 或一般靜態主機。

## 使用

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

開啟 http://127.0.0.1:8765/ 。不需帳號；準備勾選儲存在目前瀏覽器的 localStorage，不會上傳，也不代表正式考驗簽證。

- `index.html` / `site.js` / `site.css`：各級準備清單、資料分類、題庫及術科入口。
- `advanced.html`：高級考驗總覽，集中筆試、訊號、估測、永備尺與行前作業。
- `morse.html`：高級訊號實作，內嵌 [童軍摩斯密碼練習器](https://vrhikaru.github.io/morse-practice/)，並提供另開全螢幕入口。工具保留在原站，未複製或修改其程式。
- `training-theme.css`：以首頁的設計變數統一既有練習頁及工具的導覽、表單、選項、按鈕及行動裝置樣式。
- `quiz.html`：11 科題庫，單題練習與 20 題隨機測驗；網址可帶 `?bank=group&mode=quiz`。
- `advanced-questions.js`：九份新增高級題庫，共 1,882 題（急救 282 題，其餘各 200 題）。
- `questions.js`：原有個人衛生及社區公民題庫，保留既有內容。
- `assets/question-banks/`：已遮蔽答案的原題圖文，及四幅獨立估測附圖。題幹／選項以可縮放文字顯示，原圖可展開及放大。
- `measure_quiz.html`、`estimation_tool.html`：高級考驗下的估測測驗與永備尺工具。原有中文網址 `測量題庫測驗.html` 與 `童軍估測測驗練習系統.html` 也保留並套用相同視覺；雙單位練習繼續支援公分／公尺切換，共用既有的永備尺本機資料。
- `training.css`：既有練習頁的本地樣式，移除 Tailwind CDN 執行依賴。

## 資料範圍與來源

核對日期：2026-12-13。

1. [童軍總會各級進程](https://www.scout.org.tw/autopage/70/471) 與 [進程標準](https://www.scout.org.tw/autopage/70/466)。
2. [童軍／行義童軍訓練進程](https://drive.google.com/file/d/1Kd60PQYCt-lI2VNOYiHfY2qP8daRIQAI/view)：112.01.14 修正。六級完整摘錄保留在 `reference/scout-progression-112.txt`，產生分段資料供核對原文。
3. 稚齡（106 年）、幼童軍（110 年）與羅浮（文件內文 114.03.15 修正）以總會進程標準頁連結的 PDF 為來源；網站顯示重點摘要及完整原檔連結，並非全部細項。羅浮原檔名稱仍寫 104 年，採內文修正日期。
4. [115 年第 2 次高級考驗營資料](https://drive.google.com/drive/folders/1cqM9rTsXd48zTEl0ckkxOwmlL8FotpYx)：只提供學習文件連結，未匯入分隊名單。營隊考驗方式文件有部分內文標示第 1 次，網站已提示向主辦確認；不將其限時／操作方式當成全國通用標準。
5. 九份使用者提供 PDF 與該營公布題庫同名同大小。原檔對照見 `reference/published-banks.json`。保留原題與標示答案，未宣稱逐題完成最新知識審訂。運動題庫、諾規銘與格子紙目前提供原檔入口。

新題庫適用高級筆試複習；初、中級與其他階段提供標準及準備入口，尚無專屬互動題庫。正式晉級依團長及考驗單位評核。急救資料供應考複習，實作須配合教練及最新訓練。

## 維護與驗證

PDF 匯入需要 Python `pdfplumber`、`pypdfium2`、`Pillow`：

```powershell
python scripts/import_pdf_banks.py 'C:/path/to/source-pdfs'
python scripts/build_progression.py
python scripts/build_training_css.py
```

匯入會檢查每科兩種題型的連續題號、選項序號及答案範圍；結果為 `scripts/import-report.json`。`tmp/` 是忽略的本機快取，來源更新時應移除相應 `*-layout.json` 以重建。不要提交原始 PDF 或快取。

瀏覽器驗證：`scripts/verify-site.cjs`，使用 Playwright 及本機 Chrome；可設定 `CHROME_PATH`。需要先啟動上述本機伺服器。涵蓋各題庫練習／計分／檢討、17 個進程入口、本機進度保留、資料篩選、附圖及行動版寬度。

額外驗證：`scripts/verify-unified.cjs` 檢查導覽一致、舊網址、工具儲存與雙單位計分；`scripts/verify-responsive.cjs` 以 7 種手機／平板直橫向觸控模擬檢查版面與操作；`scripts/verify-morse.cjs` 檢查外站內嵌、SOS 翻譯與五個模式。這些腳本可用 `SCOUT_BASE` 指定正式站；實體裝置測試尚未進行。

所有頁面共用相同主要導覽（首頁／考驗進程／筆試練習／參考資料）；捲動時保持可見，並調整手機、平板及橫向畫面的錨點預留空間。高級工具頁另保留麵包屑與高級考驗子導覽。
