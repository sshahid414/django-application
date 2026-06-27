# Online Course App – Final Project (Assessment Feature)

A Django-based Online Course application extended with an exam/assessment feature.
Learners can browse courses, enroll, take a final exam built from questions and
multiple-choice answers, and view their evaluated results.

## Features

- Course list and course detail pages styled with Bootstrap 5
- User registration, login, and logout
- Course enrollment tracking via the `Enrollment` model
- Exam feature using the `Question`, `Choice`, and `Submission` models
- Automatic grading and an exam result page with a "Congratulations" message on success

## Project Structure

```
.
├── manage.py
├── requirements.txt
├── onlinecourse_project/        # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── onlinecourse/                # Main application
    ├── models.py                # Question, Choice, Submission + base models
    ├── admin.py                 # Inlines and admin registrations
    ├── views.py                 # submit, show_exam_result, etc.
    ├── urls.py                  # routes incl. submit & show_exam_result
    └── templates/onlinecourse/
        ├── course_list_bootstrap.html
        ├── course_details_bootstrap.html
        ├── exam_result_bootstrap.html
        ├── user_login_bootstrap.html
        └── user_registration_bootstrap.html
```

## Getting Started

1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate      # Windows (Git Bash)
# source venv/bin/activate        # macOS / Linux
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations and create an admin user:

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Open the app at <http://127.0.0.1:8000/onlinecourse/> and the admin site at
   <http://127.0.0.1:8000/admin/>.
