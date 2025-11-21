from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import CustomUser
from .serializers import UserRegisterSerializer, UserLoginSerializer, UserDetailSerializer
from rest_framework.permissions import AllowAny

# Create your views here.

class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserDetailSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user = authenticate(
                email=serializer.validated_data['email'],
                password=serializer.validated_data['password']
            )
            if user:
                refresh = RefreshToken.for_user(user)
                return Response({
                    'user': UserDetailSerializer(user).data,
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }, status=status.HTTP_200_OK)
            return Response(
                {'error': 'Неверный email или пароль'},
                status=status.HTTP_401_UNAUTHORIZED
            )
            if not user.is_active:
                return Response({'error':'Аккаунт удален'}, status=status.HTTP_403_FORBIDDEN)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        return Response({'message': 'Успешный выход'}, status=status.HTTP_200_OK)

class UserDetailView(APIView):
    def get(self, request):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Не авторизован'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        serializer = UserDetailSerializer(request.user)
        return Response(serializer.data)
    def patch(self, request):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Не авторизован'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        serializer = UserDetailSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request):
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Не авторизован'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        request.user.is_active = False
        request.user.save()
        return Response({'message': 'Аккаунт удален'}, status=status.HTTP_204_NO_CONTENT)