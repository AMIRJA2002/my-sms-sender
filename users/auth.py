from rest_framework.authentication import BaseAuthentication
from rest_framework import exceptions
from django.conf import settings
from .models import CustomUser

class ApiKeyAuthentication(BaseAuthentication):
    keyword = 'ApiKey'

    def authenticate(self, request):
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")
        api_key = None

        if auth_header:
            parts = auth_header.split()
            if len(parts) == 2 and parts[0] == self.keyword:
                api_key = parts[1]

        if not api_key:
            api_key = request.META.get("HTTP_X_API_KEY")

        if not api_key:
            return None  

        users = CustomUser.objects.exclude(api_key_hash__isnull=True).exclude(api_key_hash__exact='')
        for user in users:
            try:
                if user.check_api_key(api_key):
                    return (user, None)
            except Exception:
                continue

        raise exceptions.AuthenticationFailed('Invalid API Key')
