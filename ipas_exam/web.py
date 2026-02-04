# 核心 Web 程式 / Flask Web Server
# 負責啟動網站、抽題、顯示題目、接收答案
from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__)

API_BASE = "http://127.0.0.1:5001/api"


# =========================
# 安全解析 JSON（避免頁面錯誤）
# =========================
def safe_json(res, api_name):
    try:
        res.raise_for_status()
        return res.json()
    except Exception:
        print(f"\n❌ JSON 解析失敗：{api_name}")
        print("status code:", res.status_code)
        print("response text:")
        print(res.text)
        return None


# =========================
# 統計
# =========================
def fetch_stats():
    try:
        res = requests.get(f"{API_BASE}/stats", timeout=2)
        res.raise_for_status()
        return res.json()
    except Exception:
        return []


# =========================
# 錯題
# =========================
def fetch_wrong_list():
    try:
        res = requests.get(f"{API_BASE}/wrong", timeout=2)
        res.raise_for_status()
        return res.json()
    except Exception:
        return []

# =========================
# 主頁 / 刷題
# =========================
@app.route("/", methods=["GET", "POST"])
def exam():
    subject = request.args.get("subject")
    is_next = request.args.get("next") == "1"

    # POST 情境下補回 subject 參數
    if request.method == "POST" and not subject:
        subject = request.form.get("subject")

    # 關鍵修正：把不合法的 subject 清掉
    if subject in (None, "", "None", "全部科目"):
        subject = None

    result = None
    correct_answer = None
    current_q = None
    note = None

    # -------------------------
    # POST：送出作答，維持目前題目
    # -------------------------
    if request.method == "POST":
        qid = request.form.get("qid")
        user_answer = request.form.get("answer")

        # 送答案給 API
        res = requests.post(
            f"{API_BASE}/answer",
            json={"qid": qid, "answer": user_answer},
            timeout=2
        )
        data = safe_json(res, "/api/answer")

        if data:
            result = data.get("result")
            correct_answer = data.get("correct_answer")

        # 關鍵：用 qid 再抓「同一題」
        res_q = requests.get(
            f"{API_BASE}/question",
            params={"qid": qid},
            timeout=2
        )
        q = safe_json(res_q, "/api/question (same qid)")

        if q:
            current_q = [
                q["qid"],
                q["question"],
                q["A"],
                q["B"],
                q["C"],
                q["D"],
                q["correct"]
            ]
            note = q.get("note", "")
        

    # -------------------------
    # GET：第一次或 next=1 出新題
    # -------------------------
    else:
        # 初次進入或切換題目時出新題
        if is_next or request.args.get("subject") is not None:
            res = requests.get(
                f"{API_BASE}/question",
                params={"subject": subject},
                timeout=2
            )
            q = safe_json(res, "/api/question")

            if q:
                current_q = [
                    q["qid"],
                    q["question"],
                    q["A"],
                    q["B"],
                    q["C"],
                    q["D"],
                    q["correct"]
                ]
                note = q.get("note", "")

    return render_template(
        "exam.html",
        q=current_q,
        subject=subject,
        result=result,
        correct_answer=correct_answer,
        note=note,
        stats=fetch_stats(),
        wrong_list=fetch_wrong_list()
    )
# =========================
# 重置作答紀錄
# =========================
@app.route("/reset", methods=["POST"])
def reset():
    try:
        requests.post(f"{API_BASE}/reset", timeout=2)
    except Exception as e:
        print("reset error:", e)

    # ✅ 關鍵：不要 render_template
    # ✅ 一定要 redirect 回主頁
    return redirect(url_for("exam"))

if __name__ == "__main__":
    app.run(port=5000, debug=True)
