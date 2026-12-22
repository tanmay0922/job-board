from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import JobListing, Application
from .serializers import JobListingSerializer, ApplicationSerializer


class JobListingViewSet(viewsets.ModelViewSet):
    queryset = JobListing.objects.all()
    serializer_class = JobListingSerializer
    # Anyone can browse jobs; creating/editing/deleting needs a signed-in user.
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def apply(self, request, pk=None):
        """POST /api/jobs/<id>/apply/ — the current user applies (optionally with a 'resume' file)."""
        job = self.get_object()
        if Application.objects.filter(job=job, applicant=request.user).exists():
            return Response({'detail': 'You have already applied for this job.'}, status=status.HTTP_400_BAD_REQUEST)
        application = Application.objects.create(
            job=job,
            applicant=request.user,
            resume=request.FILES.get('resume') or '',
        )
        return Response(ApplicationSerializer(application).data, status=status.HTTP_201_CREATED)


class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # "Your Applications": only the signed-in user's own applications.
        return Application.objects.filter(applicant=self.request.user).select_related('job')

    def perform_create(self, serializer):
        serializer.save(applicant=self.request.user)
