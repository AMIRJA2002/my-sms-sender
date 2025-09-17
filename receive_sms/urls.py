from rest_framework.routers import DefaultRouter
from .views import OutgoingSMSViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'sms', OutgoingSMSViewSet, basename='sms')

urlpatterns = [
    path('api/', include(router.urls)),
]
