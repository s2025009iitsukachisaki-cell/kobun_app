from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# =====================
# 単語データ
# =====================
words = [
    {"word": "あはれ", "meanings": ["しみじみとした趣"], "example": "あはれなりと思ふ"},
    {"word": "をかし", "meanings": ["趣がある", "おもしろい"], "example": "をかしきこと多し"},
    {"word": "いと", "meanings": ["とても", "非常に"], "example": "いと美し"},
]

# 正解回数
progress = {w["word"]: 0 for w in words}

current_word = None

# =====================
# 画面表示
# =====================
@app.route("/")
def index():
    return render_template("index.html")

# =====================
# 問題取得
# =====================
@app.route("/get_question")
def get_question():
    global current_word

    candidates = [w for w in words if progress[w["word"]] < 3]

    if not candidates:
        return jsonify({"end": True})

    current_word = random.choice(candidates)

    return jsonify({
        "word": current_word["word"],
        "count": progress[current_word["word"]]
    })

# =====================
# 判定
# =====================

@app.route("/check", methods=["POST"])
def check():
    global current_word

    user_answer = request.json["answer"]

    correct = False
    for m in current_word["meanings"]:
        if m in user_answer:
            correct = True

    if correct:
        progress[current_word["word"]] += 1

    return jsonify({
        "correct": correct,
        "meanings": current_word["meanings"],
        "example": current_word["example"],
        "count": progress[current_word["word"]]
    })

# =====================
# リセット
# =====================

@app.route("/reset", methods=["POST"])
def reset():
    global progress
    progress = {w["word"]: 0 for w in words}
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    app.run(debug=True)