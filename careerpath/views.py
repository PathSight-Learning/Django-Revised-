import requests
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Field, Subfield, JobExample

def career_path(request):
    fields = Field.objects.prefetch_related('subfields').all()
    return render(request, 'careerpath/career_path.html', {'fields': fields})

def subfield_detail(request, subfield_id):
    subfield = get_object_or_404(Subfield.objects.select_related('field'), pk=subfield_id)
    jobs = (
        JobExample.objects
        .filter(
            Q(subfield=subfield) |
            Q(subfield__isnull=True, field=subfield.field)
        )
        .select_related('field', 'subfield')
        .prefetch_related('key_skills', 'learning_resources', 'real_world_projects')
        .order_by('title')
    )
    return render(request, 'careerpath/subfield_detail.html', {'subfield': subfield, 'jobs': jobs,})