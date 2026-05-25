from models.answer import Answer


class StatisticsService:

    @staticmethod
    def get_statistics(survey_id):

        answers = Answer.query.filter_by(
            survey_id=survey_id
        ).all()

        grouped = {}

        for answer in answers:

            if answer.question_id not in grouped:
                grouped[answer.question_id] = []

            grouped[answer.question_id].append(answer.answer_text)

        return grouped