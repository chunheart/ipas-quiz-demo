# 查看 SQLite 資料表 answer_log 的欄位結構
# 用於確認使用者作答紀錄資料表的設計（開發 / 除錯用）

import sqlite3

# 連線至題庫資料庫並建立 cursor 進行查詢
conn = sqlite3.connect("ipas.db")
cur = conn.cursor()

# PRAGMA table_info(表名)
# 查詢 SQLite 資料表的欄位結構（欄位名稱、型別等）
cur.execute("PRAGMA table_info(answer_log)")
cols = cur.fetchall()

# 查詢完成後關閉資料庫連線
conn.close()

print("answer_log 欄位：")
for c in cols:
    print(c)
