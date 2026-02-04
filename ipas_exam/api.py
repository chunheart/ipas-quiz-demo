# 題目 / 作答相關 API（取題、作答、統計）

from flask import Flask, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)

# =========================
# DB 路徑（固定指向 ipas_exam/ipas.db）
# =========================
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "ipas.db"


def get_db():
    return sqlite3.connect(DB_PATH)


# =========================
# 取隨機題目
# =========================
@app.route("/api/question")
def api_question():
    subject = request.args.get("subject")
    qid = request.args.get("qid")

    # 將「全部科目」與空值統一視為不指定科目
    if not subject or subject == "全部科目":
        subject = None

    conn = get_db()
    cur = conn.cursor()

    # 指定 qid 時，回傳同一題（作答後使用）
    if qid:
        try:
            qid = int(qid)
        except ValueError:
            conn.close()
            return jsonify({"error": "invalid qid"}), 400

        cur.execute("""
            SELECT
                rowid,
                question,
                option_A,
                option_B,
                option_C,
                option_D,
                answer,
                note,
                subject
            FROM questions
            WHERE rowid=?
        """, (qid,))

    # 依科目隨機抽題
    elif subject:
        cur.execute("""
            SELECT
                rowid,
                question,
                option_A,
                option_B,
                option_C,
                option_D,
                answer,
                note,
                subject
            FROM questions
            WHERE subject=?
            ORDER BY RANDOM()
            LIMIT 1
        """, (subject,))
    else:
        cur.execute("""
            SELECT
                rowid,
                question,
                option_A,
                option_B,
                option_C,
                option_D,
                answer,
                note,
                subject
            FROM questions
            ORDER BY RANDOM()
            LIMIT 1
        """)

    q = cur.fetchone()
    conn.close()

    if not q:
        return jsonify({"error": "no question"}), 404

    return jsonify({
        "qid": q[0],
        "question": q[1],
        "A": q[2],
        "B": q[3],
        "C": q[4],
        "D": q[5],
        "correct": q[6],
        "note": q[7],
        "subject": q[8]
    })

# =========================
# 作答
# =========================
@app.route("/api/answer", methods=["POST"])
def api_answer():
    data = request.json

    try:
        question_id = int(data.get("qid"))
    except Exception:
        return jsonify({"error": "invalid qid"}), 400

    user_answer = data.get("answer")

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT subject, answer
        FROM questions
        WHERE rowid=?
    """, (question_id,))
    row = cur.fetchone()

    if not row:
        conn.close()
        return jsonify({"error": "question not found"}), 404

    subject, correct_answer = row
    is_correct = 1 if user_answer == correct_answer else 0

    cur.execute("""
        INSERT INTO answer_log
        (question_rowid, subject, selected, correct, is_correct)
        VALUES (?, ?, ?, ?, ?)
    """, (question_id, subject, user_answer, correct_answer, is_correct))

    conn.commit()
    conn.close()

    return jsonify({
        "result": "correct" if is_correct else "wrong",
        "correct_answer": correct_answer
    })


# =========================
# 統計
# =========================
@app.route("/api/stats")
def api_stats():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT subject,
               COUNT(*) AS total,
               SUM(CASE WHEN is_correct=0 THEN 1 ELSE 0 END) AS wrong
        FROM answer_log
        GROUP BY subject
    """)

    rows = cur.fetchall()
    conn.close()

    return jsonify([
        {"subject": r[0], "total": r[1], "wrong": r[2]}
        for r in rows
    ])


# =========================
# 錯題
# =========================
@app.route("/api/wrong")
def api_wrong():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT q.question, a.selected, a.correct, a.subject
        FROM answer_log a
        JOIN questions q ON a.question_rowid = q.rowid
        WHERE a.is_correct=0
        ORDER BY a.id DESC
        LIMIT 10
    """)

    rows = cur.fetchall()
    conn.close()

    return jsonify([
        {
            "question": r[0],
            "user_answer": r[1],
            "correct_answer": r[2],
            "subject": r[3]
        }
        for r in rows
    ])

# =========================
# 重置作答紀錄
# =========================
@app.route("/api/reset", methods=["POST"])
def api_reset():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM answer_log")
    conn.commit()
    conn.close()

    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
