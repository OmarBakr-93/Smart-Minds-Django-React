from django.urls import path, include
from .views import ProgramViewSet, SubjectViewSet, EventViewSet, FeedbackViewSet, TeacherViewSet, TestimonialViewSet, GradeViewSet, ReviewViewSet

from rest_framework.routers import DefaultRouter


router = DefaultRouter()

router.register("programs",ProgramViewSet)
router.register("events", EventViewSet)
router.register("teachers", TeacherViewSet)
router.register("testimonials", TestimonialViewSet)
router.register("grades", GradeViewSet)
router.register("reviews", ReviewViewSet)
router.register("feedbacks", FeedbackViewSet)
router.register("subjects",SubjectViewSet)

urlpatterns = [
    path('', include(router.urls)),
]