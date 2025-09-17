import binascii
import os

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone


def generate_raw_api_key():
    return binascii.hexlify(os.urandom(20)).decode()


class CustomUser(AbstractUser):
    total_use = models.IntegerField(default=0)
    number_of_usage = models.IntegerField(default=5)
   
    api_key_hash = models.CharField(max_length=128, blank=True, null=True)
    api_key_created_at = models.DateTimeField(blank=True, null=True)

    def create_api_key(self):
        raw = generate_raw_api_key()
        hashed = make_password(raw)
        self.api_key_hash = hashed
        self.api_key_created_at = timezone.now()
        self.save(update_fields=["api_key_hash", "api_key_created_at"])
        return raw

    def revoke_api_key(self):
        self.api_key_hash = None
        self.api_key_created_at = None
        self.save(update_fields=["api_key_hash", "api_key_created_at"])

    def check_api_key(self, raw_key):
        if not self.api_key_hash:
            return False
        return check_password(raw_key, self.api_key_hash)

    def __str__(self):
        return self.username
