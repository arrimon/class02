from django.urls import path
from about.views import about_view

urlpatterns = [
    path('about/', about_view),
]