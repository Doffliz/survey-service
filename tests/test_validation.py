from services.validation_service import ValidationService


def test_validate_survey_title_success():
    assert ValidationService.validate_survey_title("Survey 1") == True


def test_validate_survey_title_fail():
    assert ValidationService.validate_survey_title("") == False


def test_validate_question_text_success():
    assert ValidationService.validate_question_text("How old are you?") == True


def test_validate_question_text_fail():
    assert ValidationService.validate_question_text("a") == False