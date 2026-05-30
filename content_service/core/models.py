from django.db import models

class Material(models.Model):
    title = models.CharField(max_length=255)
    material_type = models.CharField(max_length=10, choices=[('video', 'Video'), ('pdf', 'PDF')])
    meta_info = models.CharField(max_length=100)
    uploaded_file = models.FileField(upload_to='course_materials/', blank=True, null=True)

    def __str__(self):
        return self.title

# ONLY THE DISCUSSION FORUM TABLE LIVES HERE NOW
class ForumMessage(models.Model):
    student_name = models.CharField(max_length=150, default="Anonymous Student")
    message_text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name}: {self.message_text[:30]}"