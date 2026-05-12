from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsClient


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            return Response(serializer.validated_data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# Rota para testes

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "email": request.user.email,
            "id": request.user.id
        })
    
# Teste no postman /me is client, se for cliente funciona, se for provider retorna 403 forbidden

class MeView(APIView):
    permission_classes = [IsClient]

    def get(self, request):
        return Response({
            "email": request.user.email,
            "tipo": request.user.user_type
        })