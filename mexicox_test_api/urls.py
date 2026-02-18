from django.urls import path
from .views import HealthCheckView

urlpatterns = [
    path("api/test/health/", HealthCheckView.as_view(), name="health"),
]
