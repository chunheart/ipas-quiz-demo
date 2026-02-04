# IPAS 資安初級刷題系統（示範版）

本專案為一個以 **API + Web 分離架構** 設計的刷題系統，  
用於練習資訊安全相關基礎觀念，並模擬 IPAS 資訊安全工程師（初級）考試之刷題流程。

GitHub 公開版本僅包含 **自行改寫之示範練習題**，  
非官方 IPAS 考試題目，亦非歷屆考古題原文。  
專案重點在於 **系統架構設計、後端流程與資料處理實作展示**。

---

## 🔧 系統架構（文字架構圖）

使用者瀏覽器（Browser）
│
▼
Web Server（Flask / web.py）
－ 題目顯示
－ 作答送出
－ 結果與解析呈現
│ HTTP
▼
REST API（Flask / api.py）
－ 題目抽取
－ 作答判斷
－ 作答紀錄
－ 統計與錯題整理
│
▼
資料庫（SQLite / ipas.db）
－ 題庫資料
－ 作答紀錄


### 架構說明

- **Web 層**：僅負責畫面呈現與使用者互動，不直接操作資料庫  
- **API 層**：集中處理題目邏輯、作答判斷、統計與錯題紀錄  
- **DB 層**：使用 SQLite 儲存資料，可無痛替換為 MySQL / PostgreSQL  

此架構可輕易擴充為：

- 前後端完全分離架構  
- 行動 App 後端 API  
- 雲端服務或容器化部署  

---

## 🚀 功能說明

- 隨機抽題（可依科目）
- 作答即時判斷對錯
- 作答統計（各科作答數 / 錯題數）
- 最近錯題回顧
- 題目支援答案解析（`note` 欄位）
- Web / API 分離，方便後續系統擴充

---

## 📸 專案畫面預覽

以下為本專案之實際操作畫面（示範版）：

### 主畫面（隨機抽題）
![主畫面](screenshots/main.png)

### 作答後顯示結果與解析
![作答結果](screenshots/result.png)

### 作答統計與錯題回顧
![統計畫面](screenshots/stats.png)

---

## 📁 專案結構說明

### data/
- `ipas_questions_sample.csv`  
  示範用題庫資料（自行改寫之練習題，含答案解析 `note`）

### ipas_exam/
- `api.py`  
  題目與作答相關 API  
  （抽題、作答判斷、作答紀錄、統計、錯題查詢）

- `web.py`  
  Web 介面  
  （顯示題目、接收作答、顯示結果與答案解析）

- `templates/`  
  前端頁面模板（Flask + Jinja2）

- `check_*.py`  
  開發與除錯過程中使用的資料與結構檢查腳本

### tools/
- `import_sqlite_demo.py`  
  示範版題庫初始化工具（CSV → SQLite）

- 其他工具腳本  
  用於資料整理與開發輔助，非系統核心流程

---

## ▶️ 使用方式（示範）

### 1️⃣ 安裝套件
```bash
pip install -r requirements.txt
2️⃣ 匯入示範題庫
python tools/import_sqlite_demo.py
3️⃣ 啟動 API
python ipas_exam/api.py
4️⃣ 啟動 Web
python ipas_exam/web.py
5️⃣ 開啟瀏覽器
http://127.0.0.1:5000
🔧 Windows 快速啟動（選用）
start.bat：一鍵啟動 API 與 Web Server（Windows）

以上為開發輔助工具，非系統核心功能。

🔧 開發環境說明（Dev Server）
本專案使用 Flask development server 進行本機開發，
屬於前景執行程序，關閉執行中的終端機即可停止服務。

🧠 設計重點
使用 RESTful API 分離系統邏輯與畫面層

Web 層不直接操作資料庫

題庫資料與系統邏輯解耦，可替換資料來源

完整的錯誤與例外防守（API / JSON / DB）

可延伸至關聯式資料庫或雲端 API 架構

📌 使用技術
Python

Flask

SQLite

Jinja2

RESTful API

⚠️ 資料來源與合法性說明
本專案為 學習與系統設計示範用途，公開內容僅用於展示程式架構與實作能力。

本 GitHub Repo 不包含任何官方 IPAS 考試題目或歷屆考古題原文

專案內之題庫資料皆為 自行編寫與改寫之示範練習題

與原始考試內容相關之文件、資料或轉換工具 未公開於本 Repo