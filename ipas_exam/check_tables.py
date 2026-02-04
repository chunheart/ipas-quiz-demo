# 列出 ipas.db 中目前存在的所有資料表
# 用於確認資料庫是否初始化成功及是否連到正確的 db 檔

import sqlite3

# 連線至題庫資料庫並建立 cursor
conn = sqlite3.connect("ipas.db")
cur = conn.cursor()

# sqlite_master 為 SQLite 的系統目錄表
# 查詢所有 type 為 table 的資料表名稱
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cur.fetchall()

# 查詢完成後關閉資料庫連線
conn.close()

print("目前資料表：")
for t in tables:
    print("-", t[0])
