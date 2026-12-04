from django.urls import path, include
from .views import StudentViewSet, UserViewSet, ProfileViewSet
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register("students", StudentViewSet)
router.register("users",UserViewSet)
router.register("profiles", ProfileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]