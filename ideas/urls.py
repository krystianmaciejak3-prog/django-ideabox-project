from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IdeaViewSet, frontend

router = DefaultRouter()
router.register('ideas', IdeaViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('frontend/', frontend),
]