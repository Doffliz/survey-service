# Survey Service

A web application for creating and completing online surveys, developed using Flask and SQLAlchemy.

---

# Features

- Admin authentication
- Create surveys
- Edit surveys
- Delete surveys
- Complete surveys
- View statistics
- Store answers in the database
- Unit and integration testing

---

# Technologies Used

- Python 3
- Flask
- SQLAlchemy
- SQLite
- HTML / CSS
- Pytest
- Pytest-Cov

---

# Project Structure

```text
survey-service/
│
├── models/
├── services/
├── templates/
├── static/
├── tests/
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/Doffliz/survey-service.git
```

Navigate to the project folder:

```bash
cd survey-service
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Run the Project

```bash
python app.py
```

---

# Run Tests

```bash
pytest
```

---

# Coverage Report

```bash
pytest --cov=. --cov-report=html
```

After running the command, an HTML coverage report will be generated.

---

# Testing

The project includes:
- unit testing;
- integration testing;
- CRUD functionality testing;
- Flask routes testing;
- validation testing;
- coverage report analysis.

Total test coverage: 94%.

---

# Author

Doffliz
