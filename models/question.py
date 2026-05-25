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
        db.String(500),
        nullable=False
    )

    question_type = db.Column(
        db.String(50),
        nullable=False
    )

    options = db.relationship(
        "Option",
        backref="question",
        lazy=True,
        cascade="all, delete-orphan"
    )