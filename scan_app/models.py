from django.db import models

class SyncedScanResult(models.Model):
    ACTION_CHOICES = [
        ('identifier', 'Identifier'),
        ('diagnostiquer', 'Diagnostiquer'),
    ]

    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    result = models.CharField(max_length=255)
    timestamp = models.DateTimeField()
    image = models.ImageField(upload_to='scan_results/')

    def __str__(self):
        return f"{self.action} → {self.result} ({self.timestamp})"
