from rest_framework import serializers
from .models import JobListing, Application


class JobListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobListing
        fields = '__all__'
        read_only_fields = ['posted_by']


class ApplicationSerializer(serializers.ModelSerializer):
    # The applications page renders app.job.title, so return the job itself, not just its id.
    job = JobListingSerializer(read_only=True)
    job_id = serializers.PrimaryKeyRelatedField(source='job', queryset=JobListing.objects.all(), write_only=True)
    applicant = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Application
        fields = ['id', 'job', 'job_id', 'applicant', 'resume', 'status', 'applied_at']
        extra_kwargs = {'resume': {'required': False}}
