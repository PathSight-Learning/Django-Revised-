from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(('careerpath.urls', 'careerpath'), namespace='careerpath')),
    path('assessments/', include(('assessments.urls', 'assessments'), namespace='assessments')),
]
