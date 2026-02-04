# 示範 CSV → SQLite（不破壞既有 schema）
# 用於初始化 GitHub 公開版的示範題庫

import sqlite3
import pandas as pd
from pathlib import Path

# =========================
# 路徑設定
# =========================
# 使用 pathlib 管理專案路徑，避免硬編碼
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR.parent / "data" / "ipas_questions_sample.csv"
DB_PATH = BASE_DIR.parent / "ipas_exam" / "ipas.db"

print("📄 CSV:", CSV_PATH)
print("🗄️ DB :", DB_PATH)

# =========================
# 讀 CSV
# =========================
df = pd.read_csv(CSV_PATH, encoding="utf-8-sig")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# =========================
# 建立 questions（固定 schema）
# =========================
cur.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    question TEXT,
    option_A TEXT,
    option_B TEXT,
    option_C TEXT,
    option_D TEXT,
    answer TEXT,
    note TEXT        
)
""")

# 示範版：先清空題目
cur.execute("DELETE FROM questions")

# =========================
# INSERT（指定欄位）
# =========================
for _, row in df.iterrows():
    cur.execute("""
    INSERT INTO questions
    (subject, question, option_A, option_B, option_C, option_D, answer, note)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        row["subject"],
        row["question"],
        row["option_A"],
        row["option_B"],
        row["option_C"],
        row["option_D"],
        row["answer"],
        row["note"]
    ))

print(f"✅ 匯入 {len(df)} 題示範題")

# =========================
# answer_log
# =========================
cur.execute("""
CREATE TABLE IF NOT EXISTS answer_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_rowid INTEGER,
    subject TEXT,
    selected TEXT,
    correct TEXT,
    is_correct INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("🎉 示範版 ipas.db 初始化完成")
