from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path('user/',authenticationview.as_view()),
    path('login/',loginauthview.as_view()),

    path('access/',TokenObtainPairView.as_view()),
    path('refresh/',TokenRefreshView.as_view())
]
