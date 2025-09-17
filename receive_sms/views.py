from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.utils import timezone
from .models import OutgoingSMS
from .serializers import OutgoingSMSSerializer
from rest_framework.permissions import IsAuthenticated
from users.auth import ApiKeyAuthentication  


class OutgoingSMSViewSet(viewsets.ModelViewSet):
    authentication_classes = [ApiKeyAuthentication]
    permission_classes = [IsAuthenticated]

    queryset = OutgoingSMS.objects.all().order_by('created_at')
    serializer_class = OutgoingSMSSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['get'])
    def pending(self, request):
        qs = self.get_queryset().filter(is_sent=False)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def mark_sent(self, request, pk=None):
        obj = self.get_object()
        if obj.is_sent:
            return Response({"detail":"already marked"}, status=status.HTTP_400_BAD_REQUEST)
        obj.is_sent = True
        obj.sent_at = timezone.now()
        obj.save()
        return Response(self.get_serializer(obj).data)
