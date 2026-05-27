class ValidationService:

    @staticmethod
    def validate_survey_title(title):
        if not title:
            return False

        if len(title.strip()) < 3:
            return False

        return True

    @staticmethod
    def validate_question_text(text):
        if not text:
            return False

        if len(text.strip()) < 3:
            return False

        return True