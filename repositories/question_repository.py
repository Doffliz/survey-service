from models.question import Question

from extensions import db


class QuestionRepository:

    @staticmethod
    def get_by_survey(survey_id):

        return Question.query.filter_by(
            survey_id=survey_id
        ).all()

    @staticmethod
    def add(question):

        db.session.add(question)
        db.session.commit()

    @staticmethod
    def delete(question):

        db.session.delete(question)
        db.session.commit()