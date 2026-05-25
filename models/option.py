from extensions import db


class Option(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    question_id = db.Column(
        db.Integer,
        db.ForeignKey("question.id"),
        nullable=False
    )

    text = db.Column(
        db.String(255),
        nullable=False
    )