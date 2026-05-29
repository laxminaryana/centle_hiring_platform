from django.db import models
from django.core.validators import RegexValidator


class Student(models.Model):

    ROLE_CHOICES = (
        ('Frontend', 'Frontend'),
        ('Backend', 'Backend'),
        ('Data Analyst', 'Data Analyst'),
    )

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    college = models.CharField(max_length=200)

    skills = models.TextField()

    phone_validator = RegexValidator(
        regex=r'^\d{10}$',
        message="Phone number must be exactly 10 digits."
    )

    phone = models.CharField(
        validators=[phone_validator],
        max_length=10
    )

    role = models.CharField(
        max_length=50,
        choices=ROLE_CHOICES
    )

    projects = models.TextField()

    def __str__(self):
        return self.name