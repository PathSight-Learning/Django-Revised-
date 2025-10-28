from django.urls import path
from .views_ai import recommend_career
from . import views

app_name = "careerpath"

urlpatterns = [
    path('', views.career_path, name='career_path'),
    path('subfield/<int:subfield_id>/', views.subfield_detail, name='subfield_detail'),
    path("ai/recommend/", recommend_career, name="ai_recommend"),
]