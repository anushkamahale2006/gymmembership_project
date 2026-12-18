from django.urls import path, include
from rest_framework import routers
from .api_views import gymViewSet

router = routers.DefaultRouter()
router.register(r'gyms', gymViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]