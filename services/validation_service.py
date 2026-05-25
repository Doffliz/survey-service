class ValidationService:

    @staticmethod
    def validate_survey(title):

        if not title:
            return False

        if len(title) < 3:
            return False

        return True

    @staticmethod
    def validate_question(question):

        if not question:
            return False

        if len(question) < 2:
            return False

        return True