from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('APPLIED', 'Applied'),
        ('OA', 'Online Assessment'),
        ('INTERVIEW', 'Interview Scheduled'),
        ('OFFER', 'Offer Received'),
        ('REJECTED', 'Rejected'),
        ('WITHDRAWN', 'Withdrawn'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    company_name = models.CharField(max_length=150)
    role = models.CharField(max_length=150)
    job_link = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='APPLIED')
    date_applied = models.DateField(default=timezone.now)
    follow_up_date = models.DateField(blank=True, null=True)
    resume_version = models.CharField(max_length=100, blank=True, help_text="e.g. Resume_VoiceProcess_v2")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_applied']

    def __str__(self):
        return f"{self.company_name} - {self.role}"

    @property
    def is_followup_due(self):
        if self.follow_up_date and self.status not in ('REJECTED', 'WITHDRAWN', 'OFFER'):
            return self.follow_up_date <= timezone.now().date()
        return False
