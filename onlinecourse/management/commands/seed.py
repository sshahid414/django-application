from datetime import date

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from onlinecourse.models import (
    Course,
    Lesson,
    Instructor,
    Question,
    Choice,
    Enrollment,
)


class Command(BaseCommand):
    help = "Seed the database with a sample course, lessons, and an exam."

    def handle(self, *args, **options):
        # Admin / superuser
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser(
                username="admin",
                email="admin@example.com",
                password="admin12345",
                first_name="Site",
                last_name="Admin",
            )
            self.stdout.write(self.style.SUCCESS("Created superuser 'admin' / 'admin12345'"))

        # Learner account used to take the exam
        learner, created = User.objects.get_or_create(
            username="john",
            defaults={"first_name": "John", "last_name": "Doe"},
        )
        if created:
            learner.set_password("john12345")
            learner.save()
            self.stdout.write(self.style.SUCCESS("Created learner 'john' / 'john12345'"))

        # Instructor
        instructor_user, _ = User.objects.get_or_create(
            username="yan",
            defaults={"first_name": "Yan", "last_name": "Luo"},
        )
        instructor, _ = Instructor.objects.get_or_create(
            user=instructor_user,
            defaults={"full_time": True, "total_learners": 100},
        )

        # Course
        course, _ = Course.objects.get_or_create(
            name="Cloud Application Development with Database",
            defaults={
                "description": "Learn to build a cloud-native online course "
                "application with Django and databases.",
                "pub_date": date.today(),
                "total_enrollment": 0,
            },
        )
        course.instructors.add(instructor)

        # Lessons
        lessons = [
            (1, "Introduction to the Online Course App",
             "Overview of the application, models, and architecture."),
            (2, "Building Models and the Admin Site",
             "Designing Question, Choice, and Submission models."),
            (3, "Views, URLs, and Templates",
             "Wiring up the exam submission and result flow."),
        ]
        for order, title, content in lessons:
            Lesson.objects.get_or_create(
                course=course, order=order,
                defaults={"title": title, "content": content},
            )

        # Exam questions and choices
        exam = [
            {
                "content": "Which Django component maps URLs to views?",
                "grade": 30,
                "choices": [
                    ("The URL dispatcher (urls.py)", True),
                    ("The template engine", False),
                    ("The ORM", False),
                ],
            },
            {
                "content": "Which model stores a learner's exam answers?",
                "grade": 30,
                "choices": [
                    ("Submission", True),
                    ("Instructor", False),
                    ("Lesson", False),
                ],
            },
            {
                "content": "Select the correct statements about Django models.",
                "grade": 40,
                "choices": [
                    ("A model maps to a database table", True),
                    ("ForeignKey defines a one-to-many relationship", True),
                    ("Models can only be used with MySQL", False),
                ],
            },
        ]

        if course.question_set.count() == 0:
            for item in exam:
                question = Question.objects.create(
                    course=course, content=item["content"], grade=item["grade"]
                )
                for text, is_correct in item["choices"]:
                    Choice.objects.create(
                        question=question, content=text, is_correct=is_correct
                    )

        # Enroll the learner so they can take the exam
        Enrollment.objects.get_or_create(
            user=learner, course=course, defaults={"mode": "honor"}
        )
        course.total_enrollment = Enrollment.objects.filter(course=course).count()
        course.save()

        self.stdout.write(self.style.SUCCESS("Database seeded successfully."))
