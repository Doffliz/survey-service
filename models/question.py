from extensions import db


class Question(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    survey_id = db.Column(
        db.Integer,
        db.ForeignKey("survey.id"),
        nullable=False
    )

    text = db.Column(
        db.Text,
        nullable=False
    )

    question_type = db.Column(
        db.String(50),
        nullable=False
    )