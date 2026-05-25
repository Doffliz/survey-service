from models.answer import Answer

from extensions import db


class AnswerRepository:

    @staticmethod
    def save(answer):

        db.session.add(answer)
        db.session.commit()

    @staticmethod
    def get_by_survey(survey_id):

        return Answer.query.filter_by(
            survey_id=survey_id
        ).all()