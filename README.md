![Shaun Sun](assets/husky-nordic.svg)

嗨，我是 Shaun，來自台灣，喜歡臭豆腐。<br>
Hi, I'm Shaun from Taiwan. I build small tools in Python that take repetitive work off people's hands.

## 線上展示 · Live Demo

手機點開就能用，不用安裝。<br>
Tap a link to open it on your phone. Nothing to install.

- **[股票估值 App · Stock Evaluation](https://ga1ou.github.io/evaluation_stock/)**<br>
  隨便輸入一個名字就能進去。選公司看估值和新聞，還有一個小遊戲，可以加到手機主畫面。
- **[A question](https://ga1ou.github.io/clickme/)**<br>
  一張約會邀請，No 按鈕會自己躲開。
- **[銷售分析儀表板 · Sales Dashboard](https://ga1ou.github.io/sales_dashboard/)**<br>
  上傳 xlsx 出貨資料，畫出營收趨勢、客戶和產品排行。資料只在瀏覽器裡處理，不會上傳。
- **[一鍵訂餐廳 · Book a restaurant](https://ga1ou.github.io/book_restaurant/)**<br>
  選好餐廳、人數、日期和時間，給你一張小抄和打開訂位頁的按鈕。只能打電話的店可以直接撥號。
- **[台鐵訂票小幫手 · Taiwan Railway tickets](https://ga1ou.github.io/get_train_ticket/)**<br>
  選好車站、星期和時段，算出現在訂得到的最晚一天，給你一張小抄和打開台鐵訂票頁的按鈕。
- **[高鐵訂票小幫手 · High Speed Rail tickets](https://ga1ou.github.io/hsr_ticket/)**<br>
  選好車站、日期、時間和張數，給你一張小抄和打開高鐵訂票頁的按鈕。

### 電腦上用的工具 · Desktop tools

這三個要在 Windows 電腦上執行。手機點開可以看介紹和截圖。<br>
These three run on a Windows PC. On a phone, the links show what they do, with screenshots.

- **[台鐵訂票小幫手 · get_train_ticket](https://github.com/Ga1ou/get_train_ticket)**<br>
  選好車站、星期和時間，自動找最新開賣的車次並開出訂票表單。手機版在上面的線上展示。
- **[高鐵訂票小幫手 · hsr_ticket](https://github.com/Ga1ou/hsr_ticket)**<br>
  選好班次就幫你開好訂票網頁，附一張可以一鍵複製資料的小抄。手機版在上面的線上展示。
- **[訂餐廳小幫手 · book_restaurant](https://github.com/Ga1ou/book_restaurant)**<br>
  選好餐廳、人數、日期和時間就幫你開好訂位頁，附一張可以一鍵複製的小抄。只能打電話的店會給電話和要說的話。手機版在上面的線上展示。

## 進度 · Dashboard

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dashboard-dark.svg">
  <img src="assets/dashboard.svg" alt="專案儀表板：各專案完成度、專案用什麼做的、待辦完成比例">
</picture>

<details>
<summary><b>待辦事項 · To-do</b>（點開看每個專案的清單）</summary>
<br>

<!-- todo:start -->
| 專案 | 完成 | 進度 |
| --- | :-: | :-: |
| [get_train_ticket](https://github.com/Ga1ou/get_train_ticket) | 8 / 11 | 73% |
| [hsr_ticket](https://github.com/Ga1ou/hsr_ticket) | 6 / 9 | 67% |
| [book_restaurant](https://github.com/Ga1ou/book_restaurant) | 5 / 8 | 62% |
| [slaude_pic](https://github.com/Ga1ou/slaude_pic) | 2 / 3 | 67% |
| [帳號與安全](https://github.com/Ga1ou) | 3 / 4 | 75% |
| [selenium_sports](https://github.com/Ga1ou/selenium_sports) | 3 / 5 | 60% |

**get_train_ticket**

- [x] 自動填好台鐵的查詢與訂票表單
- [x] 用視窗選車站、星期、時間
- [x] 在視窗裡填身分證字號
- [x] 推 tag 自動打包並發布 exe
- [x] 自動測試
- [x] wiki 使用說明
- [ ] 用新視窗實際訂一次票，確認沒問題
- [x] 車種選單加上莒光、普悠瑪等
- [ ] 新增的五個車種在台鐵網站實際查一次
- [x] 手機版網頁，打開網址就能用
- [ ] 在真的手機上照小抄訂一次票

**hsr_ticket**

- [x] 用視窗選班次、填訂票人
- [x] 訂票小抄，一鍵複製資料
- [x] 推 tag 自動打包並發布 exe
- [x] 自動測試
- [x] 實際照小抄走過一次
- [x] 手機版網頁，打開網址就能用
- [ ] 在真的手機上照小抄訂一次票
- [ ] 支援來回票和其他票種
- [ ] 和 hsr_scheduler 二選一，只留一份

**book_restaurant**

- [x] 用視窗選餐廳、人數、日期、時間
- [x] 訂位小抄，一鍵複製，可以按上一步重選
- [x] 推 tag 自動打包並發布 exe
- [x] 自動測試
- [x] 手機版網頁，打開網址就能用
- [ ] 在真的手機上試撥號、LINE、加到主畫面
- [ ] 38 家店的訂位連結全部實際點開確認
- [ ] 實際照小抄訂一次位

**slaude_pic**

- [x] 14 張不同畫風的插圖
- [x] 展示用的說明頁
- [ ] 挑出最喜歡的幾種畫風

**帳號與安全**

- [x] GitHub 開啟兩步驟驗證
- [x] 公開的訂票工具都開啟安全掃描與分支保護
- [x] 清掉舊紀錄裡的手機號碼
- [ ] 替其餘公開 repo 也開啟安全掃描

**selenium_sports**

- [x] 時間到了自動開好羽球場預約頁
- [x] 排程腳本，可以指定星期幾和時間
- [x] 自動測試
- [ ] 在家裡的電腦安裝排程
- [ ] 確認場地實際幾點開放預約
<!-- todo:end -->

</details>

## 我做的東西 · Projects

| 專案 | 做什麼 | 技術 |
| --- | --- | --- |
| [get_train_ticket](https://github.com/Ga1ou/get_train_ticket) | 在台鐵網站找指定路線最新開賣的車次並開出訂票表單，有視窗介面、打包好的 exe 和手機版網頁 | Python, Selenium, Tkinter, HTML, JavaScript, GitHub Actions |
| [hsr_ticket](https://github.com/Ga1ou/hsr_ticket) | 高鐵訂票小幫手：選好班次就開好訂票網頁，附一張可一鍵複製資料的小抄，有打包好的 exe 和手機版網頁 | Python, Tkinter, HTML, JavaScript, GitHub Actions |
| [book_restaurant](https://github.com/Ga1ou/book_restaurant) | 訂餐廳小幫手：收了 38 家店，選好餐廳、人數、日期就開好訂位頁並附小抄，最後送出自己按，有打包好的 exe 和手機版網頁 | Python, Tkinter, HTML, JavaScript, GitHub Actions |
| [patagonia](https://github.com/Ga1ou/patagonia) | 蒐集台灣公司季度財報、管理 EPS 預估的桌面程式 | Python, SQLite |
| [evaluation_stock](https://github.com/Ga1ou/evaluation_stock) | 可以裝在手機上的股票估值網頁 App | HTML, JavaScript, PWA |
| [Data-Engineering-Project](https://github.com/Ga1ou/Data-Engineering-Project) | 把全球前十大銀行市值抓下來、換算幣別、存進資料庫的 ETL 流程 | Python |
| [Data-mining-project](https://github.com/Ga1ou/Data-mining-project) | 用 YouTube 統計資料預測影片的觀看數和按讚數 | Jupyter Notebook |

## 聯絡 · Contact

[LinkedIn](https://www.linkedin.com/in/shang-yi-sun-5aab1621a/)
