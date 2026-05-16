from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class VoicePost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    audio = models.FileField(upload_to='voice_posts/')
    caption = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.created_at}"
    
class VoiceMessage(models.Model):
    audio_file = models.FileField(upload_to='voice_uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"VoiceMessage #{self.id} - {self.audio_file.name}"