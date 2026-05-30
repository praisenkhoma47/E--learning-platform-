from django.db import models

class StudentProfile(models.Model):
    student_id = models.CharField(max_length=50, unique=True, default="JD001")
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128, default="password123") # NEW PASSWORD FIELD
    role = models.CharField(max_length=20, default="Student")

    def __str__(self):
        return f"{self.full_name} ({self.student_id})"
