from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogViewSet, ProfileView

router = DefaultRouter()
router.register(r'blogs', BlogViewSet, basename='blogs')

urlpatterns = [
    path('profile/', ProfileView.as_view(), name='profile'),
    path('', include(router.urls)),
    ]
