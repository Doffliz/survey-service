from models.question import Question
from models.option import Option
from models.answer import Answer


def get_statistics(survey_id):

    statistics = {}

    questions = Question.query.filter_by(
        survey_id=survey_id
    ).all()

    for question in questions:

        options = Option.query.filter_by(
            question_id=question.id
        ).all()

        total_answers = 0

        option_stats = []

        for option in options:

            count = Answer.query.filter_by(
                question_id=question.id,
                answer_text=option.text
            ).count()

            total_answers += count

            option_stats.append({
                "answer": option.text,
                "count": count
            })

        for item in option_stats:

            if total_answers > 0:

                percent = (
                    item["count"] / total_answers
                ) * 100

            else:

                percent = 0

            item["percent"] = round(percent, 1)

        statistics[question.text] = option_stats

    return statistics