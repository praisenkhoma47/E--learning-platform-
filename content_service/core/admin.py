from django.contrib import admin
from .models import Material, ForumMessage

# Only register Materials and Forum Messages on Port 8000
admin.site.register(Material)
admin.site.register(ForumMessage)
