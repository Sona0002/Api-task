from django.urls import path
from .views import RegisterView, ProtectedView
from rest_framework_simplejwt.views import TokenObtainPairView # type: ignore

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('protected/', ProtectedView.as_view(), name='protected'),
]
