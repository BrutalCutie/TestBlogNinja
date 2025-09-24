from django.urls import path
from .apps import BlogConfig
from .api import router

app_name = BlogConfig.name


urlpatterns = [
    path('api/', router.urls)
]
