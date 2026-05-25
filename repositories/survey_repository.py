from models.survey import Survey
from extensions import db


class SurveyRepository:

    @staticmethod
    def get_all():

        return Survey.query.all()

    @staticmethod
    def get_by_id(survey_id):

        return Survey.query.get(survey_id)

    @staticmethod
    def add(survey):

        db.session.add(survey)
        db.session.commit()

    @staticmethod
    def delete(survey):

        db.session.delete(survey)
        db.session.commit()