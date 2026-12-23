from django.urls import path
from drf_yasg import views

from .views import CategoryListView


app_name = 'courses'

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
]