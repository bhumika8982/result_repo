from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_result, name="add"),
    path('marksheet/<int:roll>/', views.marksheet, name='marksheet'),
]
