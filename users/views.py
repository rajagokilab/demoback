# # users/views.py

# from django.contrib.auth import get_user_model, authenticate
# from rest_framework import generics, serializers, status
# from rest_framework.response import Response
# from rest_framework.views import APIView
# from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# from rest_framework_simplejwt.tokens import RefreshToken
# from .serializers import RegisterSerializer

# User = get_user_model()

# # -------------------------------
# # Registration View
# # -------------------------------
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = RegisterSerializer

# # -------------------------------
# # Custom JWT Token Serializer
# # -------------------------------
# class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
#     @classmethod
#     def get_token(cls, user):
#         token = super().get_token(user)
#         # Add custom claims
#         token['username'] = user.username
#         token['email'] = user.email
#         return token

# # -------------------------------
# # Optional: MyTokenObtainPairView
# # -------------------------------
# class MyTokenObtainPairView(TokenObtainPairView):
#     serializer_class = MyTokenObtainPairSerializer

# # -------------------------------
# # Custom Login View (with clear errors)
# # -------------------------------
# class CustomTokenObtainPairSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     password = serializers.CharField(write_only=True)
#     access = serializers.CharField(read_only=True)
#     refresh = serializers.CharField(read_only=True)

#     def validate(self, attrs):
#         username = attrs.get("username")
#         password = attrs.get("password")

#         # Check if user exists
#         try:
#             user = User.objects.get(username=username)
#         except User.DoesNotExist:
#             raise serializers.ValidationError({"username": "User does not exist. Please register first."})

#         # Authenticate user
#         user = authenticate(username=username, password=password)
#         if not user:
#             raise serializers.ValidationError({"password": "Wrong password. Please try again."})

#         # Generate JWT tokens
#         refresh = RefreshToken.for_user(user)
#         return {
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#         }

# class CustomLoginView(APIView):
#     def post(self, request):
#         serializer = CustomTokenObtainPairSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         return Response(serializer.validated_data, status=status.HTTP_200_OK)

# users/views.py
from django.contrib.auth import get_user_model, authenticate
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, UserSerializer

User = get_user_model()

# -------------------------------
# Registration
# -------------------------------
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = []  # anyone can register

# -------------------------------
# Custom Login
# -------------------------------
class CustomLoginView(APIView):
    permission_classes = []  # allow anyone

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"detail": "Username and password required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return Response({"username": "User does not exist. Please register first."}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)
        if not user:
            return Response({"password": "Wrong password. Please try again."}, status=status.HTTP_400_BAD_REQUEST)

        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })

# -------------------------------
# Users API Root
# -------------------------------
@api_view(['GET'])
def users_root(request):
    return Response({
        "message": "Users API. Available endpoints: /register/, /login/, /token/refresh/, /all/"
    })

# -------------------------------
# List all users (admin only)
# -------------------------------
from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from .serializers import UserSerializer

User = get_user_model()

from rest_framework.permissions import IsAuthenticated

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

