from django.db import models
from django.utils import timezone

class AssessmentSession(models.Model):
    # Simple persistence of a single run
    created_at = models.DateTimeField(default=timezone.now)
    stage1_uniform_answers = models.JSONField(default=dict, blank=True)
    stage1_path_specific_answers = models.JSONField(default=dict, blank=True)
    stage2_subfield_answers = models.JSONField(default=dict, blank=True)

    # Final results
    winning_path = models.CharField(max_length=64, blank=True)
    winning_subfield = models.CharField(max_length=64, blank=True)

    # Raw scores for transparency/debug
    stage1_scores = models.JSONField(default=dict, blank=True)  # {"P1": int, "P2": int, "P3": int, "P4": int}
    path_specific_scores = models.JSONField(default=dict, blank=True)  # same keys as above
    subfield_scores = models.JSONField(default=dict, blank=True)  # {"Frontend": X, ...}

    def __str__(self):
        return f"AssessmentSession #{self.pk} @ {self.created_at:%Y-%m-%d %H:%M}"
