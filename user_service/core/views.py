from rest_framework.generics import ListCreateAPIView
from .models import StudentProfile
from .serializers import StudentProfileSerializer

class StudentProfileAPI(ListCreateAPIView):
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
