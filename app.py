from flask import (
    Flask,
    render_template,
    request,
    redirect,
    session
)

from extensions import db

from models.survey import Survey
from models.question import Question
from models.option import Option
from models.answer import Answer

from services.statistics_service import (
    get_statistics
)

app = Flask(__name__)

# =========================
# CONFIG
# =========================

app.secret_key = "super_secret_key"

app.config[
    "SQLALCHEMY_DATABASE_URI"
] = "sqlite:///survey.db"

app.config[
    "SQLALCHEMY_TRACK_MODIFICATIONS"
] = False

# =========================
# INIT DATABASE
# =========================

db.init_app(app)

with app.app_context():

    # ТИМЧАСОВО ОЧИЩАЄМО
    

    db.create_all()

# =========================
# HOME
# =========================

@app.route("/")
def index():

    surveys = Survey.query.all()

    return render_template(
        "index.html",
        surveys=surveys
    )

# =========================
# LOGIN
# =========================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    print("LOGIN PAGE OPENED")

    if request.method == "POST":

        print("POST REQUEST")

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        print(username)
        print(password)

        if (
            username == "admin"
            and
            password == "admin123"
        ):

            print("LOGIN SUCCESS")

            session["admin"] = True

            return redirect("/admin")

        print("LOGIN FAILED")

        return render_template(
            "login.html",
            error="Wrong login or password"
        )

    return render_template(
        "login.html"
    )

# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

# =========================
# ADMIN PANEL
# =========================

@app.route("/admin")
def admin():

    if not session.get("admin"):

        return redirect("/login")

    surveys = Survey.query.all()

    return render_template(
        "admin.html",
        surveys=surveys
    )

# =========================
# CREATE SURVEY
# =========================

@app.route(
    "/create-survey",
    methods=["GET", "POST"]
)
def create_survey():

    if not session.get("admin"):

        return redirect("/login")

    if request.method == "POST":

        title = request.form.get(
            "title"
        )

        description = request.form.get(
            "description"
        )

        survey = Survey(
            title=title,
            description=description
        )

        db.session.add(survey)

        db.session.commit()

        question_texts = request.form.getlist(
            "question_text[]"
        )

        question_types = request.form.getlist(
            "question_type[]"
        )

        for i in range(len(question_texts)):

            question = Question(
                survey_id=survey.id,
                text=question_texts[i],
                question_type=question_types[i]
            )

            db.session.add(question)

            db.session.commit()

            options = request.form.getlist(
                f"option_{i}[]"
            )

            for option_text in options:

                if option_text.strip():

                    option = Option(
                        question_id=question.id,
                        text=option_text
                    )

                    db.session.add(option)

        db.session.commit()

        return redirect("/admin")

    return render_template(
        "create_survey.html"
    )

# =========================
# OPEN SURVEY
# =========================

@app.route("/survey/<int:survey_id>")
def survey(survey_id):

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    for question in questions:

        question.options = Option.query.filter_by(
            question_id=question.id
        ).all()

    return render_template(
        "survey.html",
        survey=survey,
        questions=questions
    )

# =========================
# SUBMIT SURVEY
# =========================

# =========================
# SUBMIT SURVEY
# =========================

@app.route(
    "/submit/<int:survey_id>",
    methods=["POST"]
)
def submit(survey_id):

    questions = Question.query.filter_by(
        survey_id=survey_id
    ).all()

    for question in questions:

        selected_option = request.form.get(
            f"question_{question.id}"
        )

        if selected_option:

            answer = Answer(
                survey_id=survey_id,
                question_id=question.id,
                answer_text=selected_option
            )

            db.session.add(answer)

    db.session.commit()

    return redirect("/")

# =========================
# STATISTICS
# =========================

@app.route("/statistics/<int:survey_id>")
def statistics(survey_id):

    if not session.get("admin"):

        return redirect("/login")

    statistics_data = get_statistics(
        survey_id
    )

    return render_template(
        "statistics.html",
        statistics=statistics_data
    )

# =========================
# EDIT SURVEY
# =========================

# =========================
# EDIT SURVEY
# =========================

@app.route(
    "/edit/<int:survey_id>",
    methods=["GET", "POST"]
)
def edit_survey(survey_id):

    if not session.get("admin"):

        return redirect("/login")

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    for question in questions:

        question.options = Option.query.filter_by(
            question_id=question.id
        ).all()

    if request.method == "POST":

        survey.title = request.form.get(
            "title"
        )

        survey.description = request.form.get(
            "description"
        )

        for question in questions:

            question.text = request.form.get(
                f"question_{question.id}"
            )

            options = Option.query.filter_by(
                question_id=question.id
            ).all()

            for option in options:

                option.text = request.form.get(
                    f"option_{option.id}"
                )

        db.session.commit()

        return redirect("/admin")

    return render_template(
        "edit_survey.html",
        survey=survey,
        questions=questions
    )

# =========================
# DELETE SURVEY
# =========================

@app.route("/delete/<int:survey_id>")
def delete_survey(survey_id):

    if not session.get("admin"):

        return redirect("/login")

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    for question in questions:

        Option.query.filter_by(
            question_id=question.id
        ).delete()

        Answer.query.filter_by(
            question_id=question.id
        ).delete()

    Question.query.filter_by(
        survey_id=survey.id
    ).delete()

    Survey.query.filter_by(
        id=survey.id
    ).delete()

    db.session.commit()

    return redirect("/admin")

# =========================
# RUN
# =========================

if __name__ == "__main__":

    app.run(
        debug=True,
        use_reloader=False
    )