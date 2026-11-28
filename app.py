
from flask import Flask, render_template, request, redirect, url_for, session, flash
from ai_generator import generate_quiz

app = Flask(__name__)
app.secret_key = "quiz_generator_secret_key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    print("GENERATE ROUTE CALLED!")
    print("FORM DATA:", request.form)

    topic = request.form.get("topic", "").strip()
    difficulty = request.form.get("difficulty", "Easy")
    try:
        count = int(request.form.get("count", 5))

        if count not in [5, 10, 15]:
            raise ValueError

        quiz = generate_quiz(topic, difficulty, count)
        session["quiz"] = quiz

        return redirect(url_for("show_quiz"))
    except ValueError as error:
        print("ERROR:", error)
        flash(str(error) or "Please enter a valid question count.")
        return redirect(url_for("home"))
    
@app.route("/quiz")
def show_quiz():
    quiz = session.get("quiz")

    if not quiz:
        return redirect(url_for("home"))

    return render_template("quiz.html", quiz=quiz)


@app.route("/submit", methods=["POST"])
def submit():
    quiz = session.get("quiz")

    if not quiz:
        return redirect(url_for("home"))

    score = 0
    answers = []

    for index, question in enumerate(quiz["questions"]):
        selected = request.form.get(f"answer_{index}")
        correct = question["answer"]

        is_correct = selected == correct

        if is_correct:
            score += 1

        answers.append({
            "question": question["question"],
            "options": question["options"],
            "selected": selected or "Not answered",
            "correct": correct,
            "is_correct": is_correct,
            "explanation": question["explanation"]
        })

    total = len(quiz["questions"])
    percentage = round((score / total) * 100) if total else 0

    if percentage >= 80:
        performance = "Excellent work!"
    elif percentage >= 50:
        performance = "Good effort!"
    else:
        performance = "Keep practising!"

    result = {
        "topic": quiz["topic"],
        "score": score,
        "total": total,
        "percentage": percentage,
        "performance": performance,
        "answers": answers
    }

    session["result"] = result

    return redirect(url_for("show_result"))


@app.route("/result")
def show_result():
    result = session.get("result")

    if not result:
        return redirect(url_for("home"))

    return render_template("result.html", result=result)


@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
