from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session

from extensions import db

from models.survey import Survey
from models.question import Question
from models.option import Option
from models.answer import Answer
from models.user import User

app = Flask(__name__)

app.config["SECRET_KEY"] = "super_secret_key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///survey.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


with app.app_context():

    db.create_all()

    admin = User.query.filter_by(
        username="admin"
    ).first()

    if not admin:

        admin_user = User(
            username="admin",
            password="admin123"
        )

        db.session.add(admin_user)

        db.session.commit()


@app.route("/")
def index():

    surveys = Survey.query.all()

    return render_template(
        "index.html",
        surveys=surveys
    )


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")

        password = request.form.get("password")

        user = User.query.filter_by(
            username=username,
            password=password
        ).first()

        if user:

            session["admin"] = True

            return redirect(
                url_for("admin")
            )

        return render_template(
            "login.html",
            error="Wrong username or password"
        )

    return render_template(
        "login.html"
    )


@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("index")
    )


@app.route("/admin")
def admin():

    if not session.get("admin"):

        return redirect(
            url_for("login")
        )

    surveys = Survey.query.all()

    return render_template(
        "admin.html",
        surveys=surveys
    )


@app.route("/create-survey", methods=["GET", "POST"])
def create_survey():

    if not session.get("admin"):

        return redirect(
            url_for("login")
        )

    if request.method == "POST":

        title = request.form.get("title")

        question_text = request.form.get("question")

        question_type = request.form.get("question_type")

        survey = Survey(
            title=title
        )

        db.session.add(survey)

        db.session.commit()

        question = Question(
            survey_id=survey.id,
            text=question_text,
            question_type=question_type
        )

        db.session.add(question)

        db.session.commit()

        if question_type != "text":

            options = request.form.getlist(
                "options"
            )

            for option_text in options:

                if option_text.strip() != "":

                    option = Option(
                        question_id=question.id,
                        text=option_text
                    )

                    db.session.add(option)

            db.session.commit()

        return redirect(
            url_for("admin")
        )

    return render_template(
        "create_survey.html"
    )


@app.route("/edit-survey/<int:survey_id>", methods=["GET", "POST"])
def edit_survey(survey_id):

    if not session.get("admin"):

        return redirect(
            url_for("login")
        )

    survey = Survey.query.get_or_404(
        survey_id
    )

    question = Question.query.filter_by(
        survey_id=survey.id
    ).first()

    if request.method == "POST":

        survey.title = request.form.get(
            "title"
        )

        question.text = request.form.get(
            "question"
        )

        db.session.commit()

        return redirect(
            url_for("admin")
        )

    return render_template(
        "edit_survey.html",
        survey=survey,
        question=question
    )


@app.route("/delete-survey/<int:survey_id>")
def delete_survey(survey_id):

    if not session.get("admin"):

        return redirect(
            url_for("login")
        )

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    for question in questions:

        Answer.query.filter_by(
            question_id=question.id
        ).delete()

        Option.query.filter_by(
            question_id=question.id
        ).delete()

        db.session.delete(question)

    db.session.delete(survey)

    db.session.commit()

    return redirect(
        url_for("admin")
    )


@app.route("/survey/<int:survey_id>", methods=["GET", "POST"])
def survey_page(survey_id):

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    if request.method == "POST":

        for question in questions:

            answer_value = request.form.get(
                f"question_{question.id}"
            )

            if answer_value:

                answer = Answer(
                    survey_id=survey.id,
                    question_id=question.id,
                    answer_text=answer_value
                )

                db.session.add(answer)

        db.session.commit()

        return redirect(
            url_for("success")
        )

    return render_template(
        "survey.html",
        survey=survey,
        questions=questions
    )


@app.route("/statistics/<int:survey_id>")
def statistics(survey_id):

    survey = Survey.query.get_or_404(
        survey_id
    )

    questions = Question.query.filter_by(
        survey_id=survey.id
    ).all()

    data = []

    for question in questions:

        answers = Answer.query.filter_by(
            question_id=question.id
        ).all()

        data.append({
            "question": question,
            "answers": answers
        })

    return render_template(
        "statistics.html",
        survey=survey,
        data=data
    )


@app.route("/success")
def success():

    return render_template(
        "success.html"
    )


@app.errorhandler(404)
def not_found(error):

    return render_template(
        "404.html"
    ), 404


@app.errorhandler(500)
def server_error(error):

    return render_template(
        "500.html"
    ), 500


if __name__ == "__main__":

    app.run(
        debug=True,
        use_reloader=False
    )