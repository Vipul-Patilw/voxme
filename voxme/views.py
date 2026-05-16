from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions
from .models import VoicePost
from .serializers import VoicePostSerializer

class VoicePostViewSet(viewsets.ModelViewSet):
    queryset = VoicePost.objects.all().order_by('-created_at')
    serializer_class = VoicePostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from django.core.files.storage import default_storage
from voxme.models import VoiceMessage
from .serializers import VoiceMessageSerializer
class UploadVoiceView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        audio_file = request.FILES.get('audio')
        if not audio_file:
            return Response({'error': 'No audio file found'}, status=400)

        voice = VoiceMessage.objects.create(audio_file=audio_file)
        return Response({'message': 'Audio uploaded', 'data': VoiceMessageSerializer(voice).data})
    
from rest_framework.generics import ListAPIView

class VoiceMessageListView(ListAPIView):
    queryset = VoiceMessage.objects.all().order_by('-uploaded_at')
    serializer_class = VoiceMessageSerializer

