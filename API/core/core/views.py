from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.renderers import JSONRenderer 

class HelloWorldAPIView(APIView):
    renderer_classes = [JSONRenderer]

    def get(self, request):
        return Response(
            {"message": "Hello World from DRF 👋"},
            status=status.HTTP_200_OK
        )
