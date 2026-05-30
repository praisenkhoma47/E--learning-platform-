from rest_framework.generics import ListCreateAPIView
from .models import AttendanceLog
from .serializers import AttendanceLogSerializer

class AttendanceLogAPI(ListCreateAPIView):
    queryset = AttendanceLog.objects.all().order_by('-date')
    serializer_class = AttendanceLogSerializer
