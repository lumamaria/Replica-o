from django.urls import path
from . import views

app_name = 'alunos'

urlpatterns = [
    path('', views.lista, name='lista'),

]