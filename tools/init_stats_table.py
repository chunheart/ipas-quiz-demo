# 建立作答紀錄與統計用資料表（answer_log）
# 用於初始化資料庫結構（一次性執行）

import sqlite3

conn = sqlite3.connect("ipas.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS answer_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_rowid INTEGER,
    subject TEXT,
    selected TEXT,
    correct TEXT,
    is_correct INTEGER
)
""")

conn.commit()
conn.close()

print("✅ answer_log 表建立完成")
