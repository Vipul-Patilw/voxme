from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('posts', VoicePostViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('upload-voice/', UploadVoiceView.as_view()),
     path('voice-messages/', VoiceMessageListView.as_view()),
]
