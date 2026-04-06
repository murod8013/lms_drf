from rest_framework import generics, permissions, status
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken, OutstandingToken, BlacklistedToken
from rest_framework.permissions import IsAuthenticated
from .serializers import RegisterSerializer
from .selectors import get_user_by_id

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """
    Oddiy foydalanuvchi ro'yxatdan o'tishi uchun
    Admin emas, har kim ro'yxatdan o'ta oladi
    """
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]   # ← Eng muhim o'zgartirish!

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response({
            "message": "Foydalanuvchi muvaffaqiyatli ro'yxatdan o'tdi",
            "email": user.email,
            "role": user.role,
        }, status=status.HTTP_201_CREATED)


class MeView(APIView):
    """
    Joriy foydalanuvchi ma'lumotlarini qaytarish
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = get_user_by_id(request.user.id)

        return Response({
            "id": user.id,
            "email": user.email,
            "phone": user.phone,
            "role": user.role,
            "is_verified": user.is_verified,
            "avatar": user.avatar.url if user.avatar else None,
            "full_name": f"{user.first_name} {user.last_name}".strip(),
        })



class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()

            # Hozirgi access tokenni ham blacklist qilish (ixtiyoriy)
            OutstandingToken.objects.create(
                token=request.auth,
                user=request.user,
            )
            BlacklistedToken.objects.create(token=OutstandingToken.objects.last())

            return Response({"message": "Muvaffaqiyatli chiqdingiz"}, status=status.HTTP_200_OK)
        except Exception:
            return Response({"error": "Logoutda xatolik"}, status=status.HTTP_400_BAD_REQUEST)