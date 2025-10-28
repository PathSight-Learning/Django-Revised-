from django.urls import path
from . import views

app_name = "assessments"

urlpatterns = [
    path("start/", views.start, name="start"),
    path("<int:session_id>/stage1/", views.stage1_uniform, name="stage1_uniform"),
    path("<int:session_id>/stage1-refine/", views.stage1_pathspecific, name="stage1_pathspecific"),
    path("<int:session_id>/stage2/", views.stage2_subfields, name="stage2_subfields"),
    path("<int:session_id>/results/", views.results, name="results"),
]
