from django.db import models

class AttendanceLog(models.Model):
    student_name = models.CharField(max_length=150, default="John Doe")
    module_name = models.CharField(max_length=150, default="Software Engineering")
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, default="Present")

    def __str__(self):
        return f"{self.student_name} - {self.module_name} ({self.date})"