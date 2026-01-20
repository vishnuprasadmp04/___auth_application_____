"""
URL configuration for Authapplication project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accound.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',LoginView.as_view(),name='LOGIN'),
    path('signup',SignUpView.as_view(),name='Signup'),
    path('OTP',VerifyOtpView.as_view(),name='OTP'),
    path('profileview',profileView.as_view(),name='profile'),
    path('HOME',HomeView.as_view(),name='HOME'),
    path('LOGOUT',LogoutView.as_view(),name='LOGOUT'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
