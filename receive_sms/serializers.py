from rest_framework import serializers
from .models import OutgoingSMS

class OutgoingSMSSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutgoingSMS
        fields = ['id', 'phone_number', 'otp', 'message', 'is_sent', 'created_at', 'sent_at']
        read_only_fields = ['is_sent', 'created_at', 'sent_at', 'id']
