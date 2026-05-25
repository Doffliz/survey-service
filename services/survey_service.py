from models.survey import Survey
from models.question import Question
from models.option import Option

from extensions import db


class SurveyService:

    @staticmethod
    def get_all_surveys():

        return Survey.query.all()

    @staticmethod
    def get_survey_by_id(survey_id):

        return Survey.query.get(survey_id)

    @staticmethod
    def delete_survey(survey_id):

        survey = Survey.query.get(survey_id)

        if survey:

            db.session.delete(survey)
            db.session.commit()

    @staticmethod
    def create_survey(title, questions_data):

        survey = Survey(
            title=title
        )

        db.session.add(survey)
        db.session.commit()

        for question_data in questions_data:

            question = Question(
                survey_id=survey.id,
                text=question_data["text"],
                question_type=question_data["type"]
            )

            db.session.add(question)
            db.session.commit()

            if question.question_type in [
                "radio",
                "checkbox"
            ]:

                for option_text in question_data["options"]:

                    if option_text.strip():

                        option = Option(
                            question_id=question.id,
                            text=option_text
                        )

                        db.session.add(option)

        db.session.commit()

        return survey