from flask import Flask, render_template, request, redirect, url_for
from data.questions import questions

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/interview", methods=["GET", "POST"])
def interview():
    if request.method == "POST":
        score = 0

        for i, q in enumerate(questions):
            user_answer = request.form.get(f"q{i}")

            if user_answer and user_answer.strip().lower() == q["answer"].strip().lower():
                score += 1

        return redirect(url_for("result", score=score))

    return render_template("interview.html", questions=questions)

@app.route("/result")
def result():
    score = request.args.get("score", 0)

    return render_template(
        "result.html",
        score=score,
        total=len(questions)
    )

if __name__ == "__main__":
    app.run(debug=True)