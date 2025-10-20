from django.urls import path

from .views import detail, list, home

app_name = 'workers'

urlpatterns = [
    path('', home),
    path('list/', list),
    path('person/<int:pk>/', detail),
]

