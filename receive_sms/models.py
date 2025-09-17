from django.db import models

class OutgoingSMS(models.Model):
    phone_number = models.CharField(max_length=32)   # مخاطب
    otp = models.CharField(max_length=32, blank=True, null=True)
    message = models.TextField()
    is_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.phone_number} | sent={self.is_sent}"
