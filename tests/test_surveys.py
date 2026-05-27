import sys
import os
import pytest

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            '..'
        )
    )
)

from app import app
from extensions import db

from models.survey import Survey
from models.question import Question
from models.option import Option
from models.answer import Answer


@pytest.fixture
def client():

    app.config['TESTING'] = True

    app.config[
        "SQLALCHEMY_DATABASE_URI"
    ] = "sqlite:///:memory:"

    with app.test_client() as client:

        with app.app_context():

            db.create_all()

            yield client

            db.session.remove()
            db.drop_all()


@pytest.fixture
def admin_client(client):

    with client.session_transaction() as session:

        session["admin"] = True

    return client


@pytest.fixture
def sample_survey():

    survey = Survey(
        title="Test Survey",
        description="Description"
    )

    db.session.add(survey)
    db.session.commit()

    question = Question(
        survey_id=survey.id,
        text="Favorite color?",
        question_type="single"
    )

    db.session.add(question)
    db.session.commit()

    option1 = Option(
        question_id=question.id,
        text="Red"
    )

    option2 = Option(
        question_id=question.id,
        text="Blue"
    )

    db.session.add(option1)
    db.session.add(option2)

    db.session.commit()

    return survey


# =========================
# HOME
# =========================

def test_home_page(client):

    response = client.get('/')

    assert response.status_code == 200


# =========================
# LOGIN
# =========================

def test_login_page(client):

    response = client.get('/login')

    assert response.status_code == 200


def test_login_success(client):

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "admin123"
        },
        follow_redirects=True
    )

    assert response.status_code == 200


def test_login_fail(client):

    response = client.post(
        "/login",
        data={
            "username": "wrong",
            "password": "wrong"
        }
    )

    assert b"Wrong login or password" in response.data


# =========================
# ADMIN
# =========================

def test_admin_page(client):

    response = client.get('/admin')

    assert response.status_code == 302


# =========================
# CREATE SURVEY
# =========================

def test_create_survey_page(
    admin_client
):

    response = admin_client.get(
        '/create-survey'
    )

    assert response.status_code == 200


def test_create_survey(
    admin_client
):

    response = admin_client.post(
        "/create-survey",
        data={
            "title": "Survey",
            "description": "Test",
            "question_text[]": [
                "Question 1"
            ],
            "question_type[]": [
                "single"
            ],
            "option_0[]": [
                "Yes",
                "No"
            ]
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    survey = Survey.query.filter_by(
        title="Survey"
    ).first()

    assert survey is not None


# =========================
# OPEN SURVEY
# =========================

def test_open_survey(
    client,
    sample_survey
):

    response = client.get(
        f"/survey/{sample_survey.id}"
    )

    assert response.status_code == 200

    assert b"Test Survey" in response.data


# =========================
# SUBMIT SURVEY
# =========================

def test_submit_survey(
    client,
    sample_survey
):

    question = Question.query.filter_by(
        survey_id=sample_survey.id
    ).first()

    response = client.post(
        f"/submit/{sample_survey.id}",
        data={
            f"question_{question.id}": "Red"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    answers = Answer.query.all()

    assert len(answers) == 1


# =========================
# SUBMIT EMPTY
# =========================

def test_submit_empty_answers(
    client,
    sample_survey
):

    response = client.post(
        f"/submit/{sample_survey.id}",
        data={},
        follow_redirects=True
    )

    assert response.status_code == 200

    answers = Answer.query.all()

    assert len(answers) == 0


# =========================
# STATISTICS
# =========================

def test_statistics_page(
    admin_client,
    sample_survey
):

    response = admin_client.get(
        f"/statistics/{sample_survey.id}"
    )

    assert response.status_code == 200


# =========================
# EDIT SURVEY
# =========================

def test_edit_survey(
    admin_client,
    sample_survey
):

    question = Question.query.filter_by(
        survey_id=sample_survey.id
    ).first()

    options = Option.query.filter_by(
        question_id=question.id
    ).all()

    response = admin_client.post(
        f"/edit/{sample_survey.id}",
        data={
            "title": "Updated Survey",
            "description": "Updated Description",

            f"question_{question.id}":
            "Updated Question",

            f"option_{options[0].id}":
            "Updated Option 1",

            f"option_{options[1].id}":
            "Updated Option 2"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    updated = Survey.query.get(
        sample_survey.id
    )

    assert updated.title == "Updated Survey"


# =========================
# DELETE SURVEY
# =========================

def test_delete_survey(
    admin_client,
    sample_survey
):

    response = admin_client.get(
        f"/delete/{sample_survey.id}",
        follow_redirects=True
    )

    assert response.status_code == 200

    deleted = Survey.query.get(
        sample_survey.id
    )

    assert deleted is None


# =========================
# DELETE WITHOUT LOGIN
# =========================

def test_delete_without_admin(
    client,
    sample_survey
):

    response = client.get(
        f"/delete/{sample_survey.id}"
    )

    assert response.status_code == 302


# =========================
# LOGOUT
# =========================

def test_logout(admin_client):

    response = admin_client.get(
        "/logout",
        follow_redirects=True
    )

    assert response.status_code == 200


# =========================
# 404 PAGE
# =========================

def test_404_page(client):

    response = client.get(
        "/survey/999999"
    )

    assert response.status_code == 404