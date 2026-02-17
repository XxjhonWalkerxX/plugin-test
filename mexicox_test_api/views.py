from rest_framework.views import APIView
from rest_framework.response import Response


class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({
            "status": "ok",
            "service": "mexicox_test_api",
            "message": "Endpoint funcionando correctamente"
        })
