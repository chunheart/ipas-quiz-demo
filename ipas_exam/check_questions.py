# 查看 SQLite 資料表 questions 的欄位結構
# 用於確認題目資料表設計（開發 / 除錯用）

import sqlite3

# 連線至題庫資料庫並建立 cursor
conn = sqlite3.connect("ipas.db")
cur = conn.cursor()

# PRAGMA table_info(questions)
# 查詢 questions 資料表的欄位名稱、型別與順序
cur.execute("PRAGMA table_info(questions)")
cols = cur.fetchall()

# 查詢完成後關閉資料庫連線
conn.close()

# 輸出 questions 資料表的完整欄位結構
print("questions 欄位：")
for c in cols:
    print(c)
