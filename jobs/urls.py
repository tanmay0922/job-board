from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobListingViewSet, ApplicationViewSet

router = DefaultRouter()
# "jobs" matches the frontend (/api/jobs/<id>/) and the README's documented API.
router.register(r'jobs', JobListingViewSet, basename='job')
router.register(r'applications', ApplicationViewSet, basename='application')

urlpatterns = [
    path('', include(router.urls)),
]
