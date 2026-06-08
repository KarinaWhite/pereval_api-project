from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PerevalSerializer

class SubmitData(APIView):
    def post(self, request):
        serializer = PerevalSerializer(data=request.data)
        if serializer.is_valid():
            pereval = serializer.save()
            return Response({
                "status": 200,
                "message": "Отправлено успешно",
                "id": pereval.id
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "status": 400,
                "message": "Bad Request",
                "id": None
            }, status=status.HTTP_400_BAD_REQUEST)