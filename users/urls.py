from django.urls import path
from .apps import UsersConfig
from .api import router

app_name = UsersConfig.name


urlpatterns = [
    path('api/', router.urls)
]
