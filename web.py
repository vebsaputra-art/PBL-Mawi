from functools import wraps
import json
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


def correct_actions(quiz_item):
    """Kembalikan daftar tindakan benar sebagai list."""
    tindakan = quiz_item["tindakan_benar"]
    if isinstance(tindakan, (list, tuple)):
        return list(tindakan)
    return [tindakan]


def is_multi_select(quiz_item):
    """Tentukan apakah quiz mengizinkan lebih dari satu pilihan tindakan."""
    return bool(quiz_item.get("multi_pilih")) or isinstance(
        quiz_item["tindakan_benar"], (list, tuple)
    )


def normalize_selected(chosen):
    """Normalisasi pilihan peserta menjadi list string tanpa duplikat."""
    if isinstance(chosen, (list, tuple)):
        return list(dict.fromkeys(str(item).strip() for item in chosen if str(item).strip()))
    value = str(chosen).strip() if chosen else ""
    return [value] if value else []


SIMULATION_MODES = (
    "desktop_sim",
    "email_sim",
    "mobile_wifi_sim",
    "call_sim",
    "qr_sim",
    "hash_sim",
    "permission_sim",
    "privacy_sim",
)


def is_simulation(quiz_item):
    """Tentukan apakah kasus menggunakan mode simulasi interaktif."""
    return quiz_item.get("mode") in SIMULATION_MODES and bool(quiz_item.get("aksi"))


def is_answer_correct(quiz_item, chosen):
    """Periksa apakah jawaban atau hasil simulasi peserta tepat."""
    if isinstance(chosen, dict) and chosen.get("mode") in SIMULATION_MODES:
        return bool(chosen.get("is_correct"))
    return set(normalize_selected(chosen)) == set(correct_actions(quiz_item))


def quiz_points(quiz_item):
    """Ambil bobot poin maksimal untuk satu kasus."""
    return int(quiz_item.get("poin", 100))


def quiz_penalty(quiz_item):
    """Ambil pengurangan poin untuk setiap langkah yang salah."""
    return int(quiz_item.get("penalti_salah", 25))


def earned_quiz_points(quiz_item, chosen):
    """Hitung poin yang diperoleh peserta untuk satu kasus."""
    if isinstance(chosen, dict) and chosen.get("mode") in SIMULATION_MODES:
        return int(chosen.get("poin", 0))
    if is_answer_correct(quiz_item, chosen):
        return quiz_points(quiz_item)
    return -quiz_penalty(quiz_item)


def calculate_points(answers):
    """Hitung total poin yang diperoleh peserta dan total poin maksimal."""
    total_points = sum(quiz_points(item) for item in QUIZZES)
    earned_points = sum(
        earned_quiz_points(item, answers[str(item["id"])])
        for item in QUIZZES
        if str(item["id"]) in answers
    )
    return earned_points, total_points


def shuffled_options(quiz_item):
    """Gabungkan tindakan benar dan kesalahpahaman lalu acak secara konsisten per peserta."""
    options = [*correct_actions(quiz_item), *quiz_item["kesalahpahaman"]]
    seed = f"{session.get('pseudonim_id', '')}:{quiz_item['id']}"
    random.Random(seed).shuffle(options)
    return options


def shuffled_simulation_actions(quiz_item):
    """Acak urutan tombol tindakan simulasi secara konsisten per peserta."""
    actions = list(quiz_item["aksi"])
    seed = f"{session.get('pseudonim_id', '')}:{quiz_item['id']}:sim"
    random.Random(seed).shuffle(actions)
    return actions


def evaluate_desktop_sim(quiz_item, payload):
    """Validasi hasil simulasi desktop yang dikirim dari browser."""
    if not isinstance(payload, dict):
        return None, "Data simulasi tidak valid."

    required_ids = [item["id"] for item in quiz_item.get("bukti", [])]
    found_ids = payload.get("evidence_found", [])
    if not isinstance(found_ids, list) or not set(required_ids).issubset(set(found_ids)):
        return None, "Kumpulkan semua bukti pada simulasi terlebih dahulu."

    act_map = {item["id"]: item for item in quiz_item.get("aksi", [])}
    chosen_id = payload.get("chosen_action", "")
    chosen_act = act_map.get(chosen_id)
    if not chosen_act or not chosen_act.get("benar"):
        return None, "Pilih tindakan perbaikan yang tepat pada simulasi terlebih dahulu."

    if not payload.get("auto_update"):
        return None, "Aktifkan langkah pencegahan sebelum menyelesaikan kasus."

    raw_wrong = payload.get("wrong_actions", [])
    wrong_counts = {}
    wrong_order = []
    if isinstance(raw_wrong, list):
        for wid in raw_wrong:
            w_act = act_map.get(wid)
            if w_act and not w_act.get("benar"):
                label = w_act["label"]
                wrong_counts[label] = wrong_counts.get(label, 0) + 1
                if label not in wrong_order:
                    wrong_order.append(label)

    wrong_labels = [
        f"{label} ({wrong_counts[label]}x)" if wrong_counts[label] > 1 else label
        for label in wrong_order
    ]
    total_wrong = sum(wrong_counts.values())
    max_poin = quiz_points(quiz_item)
    penalti = quiz_penalty(quiz_item)
    poin = max_poin - penalti * total_wrong

    return {
        "mode": quiz_item.get("mode", "desktop_sim"),
        "is_correct": True,
        "chosen_label": chosen_act["label"],
        "wrong_attempts": wrong_labels,
        "evidence_count": len(required_ids),
        "auto_update": True,
        "poin": poin,
        "summary": quiz_item["pencegahan"]["ringkasan"],
    }, None



def validasi_masuk(username, kelompok):
    """Validasi nama samaran dan status responden."""
    if len(username) < 3:
        return "Nama samaran minimal 3 karakter."
    if len(username) > 50:
        return "Nama samaran maksimal 50 karakter."
    if "@" in username or re.search(r"\d{8,}", username) or username.isdigit():
        return "Jangan Gunakan Nama Asli, Email, atau NIM Anda!"
    if kelompok not in ALLOWED_GROUPS:
        return "Pilih status yang tersedia."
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
    # Simulasi terkunci sampai pretest selesai.
    if "pretest_score" not in session:
        return redirect(url_for("pretest"))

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
        correct_list = correct_actions(quiz_item)

        if is_simulation(quiz_item):
            sim_actions_btns = shuffled_simulation_actions(quiz_item)
            try:
                payload = json.loads(request.form.get("sim_payload", "{}"))
            except (ValueError, TypeError):
                payload = {}

            sim_result, sim_error = evaluate_desktop_sim(quiz_item, payload)
            if sim_error:
                earned_points, total_points = calculate_points(answers)
                return render_template(
                    "quiz.html",
                    step_num=step + 1,
                    total=total,
                    quiz=quiz_item,
                    sim_actions_btns=sim_actions_btns,
                    options=[],
                    multi_select=False,
                    correct_list=correct_list,
                    selected=[],
                    earned_points=earned_points,
                    total_points=total_points,
                    feedback=None,
                    error=sim_error,
                    **session_context(),
                )

            answers[str(quiz_item["id"])] = sim_result
            session["answers"] = answers
            earned_points, total_points = calculate_points(answers)

            return render_template(
                "quiz.html",
                step_num=step + 1,
                total=total,
                quiz=quiz_item,
                sim_actions_btns=sim_actions_btns,
                options=[],
                multi_select=False,
                correct_list=correct_list,
                selected=[],
                earned_points=earned_points,
                total_points=total_points,
                feedback={
                    "mode": sim_result["mode"],
                    "chosen_list": [sim_result["chosen_label"]],
                    "wrong_attempts": sim_result["wrong_attempts"],
                    "summary": sim_result["summary"],
                    "poin": sim_result["poin"],
                    "max_poin": quiz_points(quiz_item),
                    "is_correct": True,
                },
                is_last=next_unanswered_index(answers) is None,
                error=None,
                **session_context(),
            )

        options = shuffled_options(quiz_item)
        multi_select = is_multi_select(quiz_item)

        if multi_select:
            raw_choices = request.form.getlist("choices")
            selected = normalize_selected(raw_choices)
            valid_selection = bool(selected) and all(item in options for item in selected)
            stored_answer = selected
            empty_error = "Silakan centang minimal satu tindakan mitigasi."
        else:
            choice = request.form.get("choice", "").strip()
            selected = [choice] if choice else []
            valid_selection = choice in options
            stored_answer = choice
            empty_error = "Silakan pilih salah satu tindakan."

        if not valid_selection:
            earned_points, total_points = calculate_points(answers)
            return render_template(
                "quiz.html",
                step_num=step + 1,
                total=total,
                quiz=quiz_item,
                sim_actions_btns=[],
                options=options,
                multi_select=multi_select,
                correct_list=correct_list,
                selected=selected,
                earned_points=earned_points,
                total_points=total_points,
                feedback=None,
                error=empty_error,
                **session_context(),
            )

        answers[str(quiz_item["id"])] = stored_answer
        session["answers"] = answers
        earned_points, total_points = calculate_points(answers)

        return render_template(
            "quiz.html",
            step_num=step + 1,
            total=total,
            quiz=quiz_item,
            sim_actions_btns=[],
            options=options,
            multi_select=multi_select,
            correct_list=correct_list,
            selected=selected,
            earned_points=earned_points,
            total_points=total_points,
            feedback={
                "mode": "quiz",
                "chosen_list": selected,
                "is_correct": is_answer_correct(quiz_item, stored_answer),
            },
            is_last=next_unanswered_index(answers) is None,
            error=None,
            **session_context(),
        )

    idx = next_unanswered_index(answers)
    if idx is None:
        return redirect(url_for("result"))

    quiz_item = QUIZZES[idx]
    earned_points, total_points = calculate_points(answers)
    return render_template(
        "quiz.html",
        step_num=idx + 1,
        total=total,
        quiz=quiz_item,
        sim_actions_btns=shuffled_simulation_actions(quiz_item) if is_simulation(quiz_item) else [],
        options=[] if is_simulation(quiz_item) else shuffled_options(quiz_item),
        multi_select=is_multi_select(quiz_item),
        correct_list=correct_actions(quiz_item),
        selected=[],
        earned_points=earned_points,
        total_points=total_points,
        feedback=None,
        error=None,
        **session_context(),
    )


@app.route("/pretest", methods=["GET", "POST"])
@login_required
def pretest():
    # Pretest hanya dikerjakan sekali per login.
    if "pretest_score" in session:
        return redirect(url_for("index"))
    if request.method == "POST":
        skor = request.form.get("skor", "")
        if skor in ("0", "1", "2", "3", "4", "5"):
            session["pretest_score"] = int(skor)
            return redirect(url_for("index"))
    return render_template("pretest.html")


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
        raw_chosen = answers.get(str(item["id"]), "")
        correct_list = correct_actions(item)
        is_correct = is_answer_correct(item, raw_chosen)
        if is_correct:
            score += 1

        if isinstance(raw_chosen, dict) and raw_chosen.get("mode") in SIMULATION_MODES:
            chosen_list = [raw_chosen.get("chosen_label", "")]
            summary = raw_chosen.get("summary")
            myth_triggered = raw_chosen.get("wrong_attempts", [])
        else:
            chosen_list = normalize_selected(raw_chosen)
            summary = None
            myth_triggered = []

        review.append(
            {
                "mode": item.get("mode", ""),
                "judul": item["judul"],
                "mitos": item["mitos"],
                "chosen_list": chosen_list,
                "correct_list": correct_list,
                "is_correct": is_correct,
                "poin": earned_quiz_points(item, raw_chosen),
                "max_poin": quiz_points(item),
                "summary": summary,
                "myth_triggered": myth_triggered,
            }
        )

    total = len(QUIZZES)
    score_pct = round(score * 100 / total)
    earned_points, total_points = calculate_points(answers)
    return render_template(
        "result.html",
        score=score,
        total=total,
        score_pct=score_pct,
        earned_points=earned_points,
        total_points=total_points,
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
            session.pop("pretest_score", None)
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
