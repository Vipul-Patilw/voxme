from rest_framework import serializers
from .models import VoicePost
from django.contrib.auth.models import User

class VoicePostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = VoicePost
        fields = ['id', 'user', 'username', 'audio', 'caption', 'created_at']

from rest_framework import serializers
from .models import VoiceMessage

class VoiceMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = VoiceMessage
        fields = ['id', 'audio_file', 'uploaded_at']