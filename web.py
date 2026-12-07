from functools import wraps
import os
import random
import re
import secrets
from flask import Flask, redirect, render_template, request, session, url_for
from quizzes import QUIZZES

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

ALLOWED_GROUPS = ("Mahasiswa IT", "Mahasiswa umum", "Staf")


def login_required(view):
    """Arahkan ke halaman login jika peserta belum masuk."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "username" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def session_context():
    """Ambil data identitas peserta dari session."""
    return {
        "username": session["username"],
        "kelompok": session.get("kelompok", "-"),
        "pseudonim_id": session.get("pseudonim_id", "-"),
    }


def next_unanswered_index(answers):
    """Cari indeks quiz berikutnya yang belum dijawab, atau None jika selesai."""
    for idx, item in enumerate(QUIZZES):
        if str(item["id"]) not in answers:
            return idx
    return None


def shuffled_options(quiz_item):
    """Gabungkan tindakan benar dan kesalahpahaman lalu acak secara konsisten per peserta."""
    options = [quiz_item["tindakan_benar"], *quiz_item["kesalahpahaman"]]
    seed = f"{session.get('pseudonim_id', '')}:{quiz_item['id']}"
    random.Random(seed).shuffle(options)
    return options


def validasi_masuk(username, kelompok):
    """Validasi nama samaran dan kelompok responden."""
    if len(username) < 3:
        return "Nama samaran minimal 3 karakter."
    if "@" in username or re.search(r"\d{8,}", username) or username.isdigit():
        return "Jangan gunakan nama asli, email, atau NIM."
    if kelompok not in ALLOWED_GROUPS:
        return "Pilih kelompok yang tersedia."
    return None


@app.route("/")
@login_required
def index():
    return render_template("index.html", **session_context())


@app.route("/tutorial")
@login_required
def tutorial():
    return render_template("tutorial.html", **session_context())


@app.route("/quiz", methods=["GET", "POST"])
@login_required
def quiz():
    total = len(QUIZZES)
    if total == 0:
        return redirect(url_for("index"))

    answers = dict(session.get("answers", {}))

    if request.method == "POST":
        try:
            step = int(request.form.get("step", ""))
        except ValueError:
            return redirect(url_for("quiz"))

        if not (0 <= step < total):
            return redirect(url_for("quiz"))

        quiz_item = QUIZZES[step]
        options = shuffled_options(quiz_item)
        choice = request.form.get("choice", "").strip()

        if choice not in options:
            return render_template(
                "quiz.html",
                step_num=step + 1,
                total=total,
                quiz=quiz_item,
                options=options,
                feedback=None,
                error="Silakan pilih salah satu tindakan.",
                **session_context(),
            )

        answers[str(quiz_item["id"])] = choice
        session["answers"] = answers

        return render_template(
            "quiz.html",
            step_num=step + 1,
            total=total,
            quiz=quiz_item,
            options=options,
            feedback={
                "chosen": choice,
                "is_correct": choice == quiz_item["tindakan_benar"],
            },
            is_last=next_unanswered_index(answers) is None,
            error=None,
            **session_context(),
        )

    idx = next_unanswered_index(answers)
    if idx is None:
        return redirect(url_for("result"))

    quiz_item = QUIZZES[idx]
    return render_template(
        "quiz.html",
        step_num=idx + 1,
        total=total,
        quiz=quiz_item,
        options=shuffled_options(quiz_item),
        feedback=None,
        error=None,
        **session_context(),
    )


@app.route("/quiz/reset", methods=["POST"])
@login_required
def reset_quiz():
    session.pop("answers", None)
    return redirect(url_for("quiz"))


@app.route("/result")
@login_required
def result():
    answers = session.get("answers", {})
    if not QUIZZES or next_unanswered_index(answers) is not None:
        return redirect(url_for("quiz"))

    review = []
    score = 0
    for item in QUIZZES:
        chosen = answers.get(str(item["id"]), "")
        is_correct = chosen == item["tindakan_benar"]
        if is_correct:
            score += 1
        review.append(
            {
                "judul": item["judul"],
                "mitos": item["mitos"],
                "chosen": chosen,
                "tindakan_benar": item["tindakan_benar"],
                "is_correct": is_correct,
            }
        )

    total = len(QUIZZES)
    score_pct = round(score * 100 / total)
    return render_template(
        "result.html",
        score=score,
        total=total,
        score_pct=score_pct,
        review=review,
        **session_context(),
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    username = ""
    kelompok = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        kelompok = request.form.get("kelompok", "").strip()

        error = validasi_masuk(username, kelompok)
        if error is None:
            session["username"] = username
            session["kelompok"] = kelompok
            session["pseudonim_id"] = f"USR-{secrets.token_hex(3).upper()}"
            session.pop("answers", None)
            return redirect(url_for("index"))

    return render_template(
        "login.html",
        error=error,
        username=username,
        kelompok=kelompok,
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
