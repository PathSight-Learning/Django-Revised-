# assessments/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django import forms

from .models import AssessmentSession
from .constants import (
    STAGE1_UNIFORM,
    PATH_SPECIFIC,
    SUBFIELD_QUESTION_SETS,
)

# ---------- form builder ----------
def _build_dynamic_form(question_spec_list):
    """
    Build a Form subclass with fields declared at init time.
    Supports 'single' and 'multi_max2'.
    """
    class DynamicForm(forms.Form):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            for q in question_spec_list:
                options = [opt for opt, _ in q["options"]]
                if q["type"] == "single":
                    self.fields[q["key"]] = forms.ChoiceField(
                        label=q["prompt"],
                        choices=[(opt, opt) for opt in options],
                        widget=forms.RadioSelect,
                        required=True,
                    )
                elif q["type"] == "multi_max2":
                    self.fields[q["key"]] = forms.MultipleChoiceField(
                        label=q["prompt"],
                        choices=[(opt, opt) for opt in options],
                        widget=forms.CheckboxSelectMultiple,
                        required=True,
                    )
                else:
                    raise ValueError(f"Unknown question type: {q['type']}")

        # enforce 1–2 choices for multi_max2
        def clean(self):
            cleaned = super().clean()
            for q in question_spec_list:
                if q["type"] == "multi_max2":
                    vals = cleaned.get(q["key"], [])
                    if not (1 <= len(vals) <= 2):
                        self.add_error(q["key"], "Please choose 1 or 2 options.")
            return cleaned

    return DynamicForm

# ---------- scoring helpers ----------
def _add_scores(total: dict, delta: dict):
    for k, v in delta.items():
        total[k] = total.get(k, 0) + int(v)
    return total

def score_stage1_uniform(form_data: dict) -> dict:
    paths = {p: 0 for p in {k for q in STAGE1_UNIFORM for k in q["options"][0][1].keys()}}
    for q in STAGE1_UNIFORM:
        picked = form_data.get(q["key"])
        if not picked:
            continue
        if q["type"] == "single":
            for opt_text, deltas in q["options"]:
                if picked == opt_text:
                    _add_scores(paths, deltas)
                    break
        elif q["type"] == "multi_max2":
            for chosen in picked:
                for opt_text, deltas in q["options"]:
                    if chosen == opt_text:
                        _add_scores(paths, deltas)
                        break
    return paths

def pick_top_paths(scores: dict, n=2):
    return [k for k, _ in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:n]]

def score_path_specific(path: str, answers: dict) -> dict:
    sub = {}
    for q in PATH_SPECIFIC[path]:
        picked = answers.get(q["key"])
        if not picked:
            continue
        for opt_text, deltas in q["options"]:
            if picked == opt_text:
                _add_scores(sub, deltas)
                break
    return sub

def choose_winning_path(base: dict, refinements: dict) -> str:
    augmented = base.copy()
    for p, submap in refinements.items():
        augmented[p] = augmented.get(p, 0) + sum(submap.values())
    return max(augmented.items(), key=lambda kv: (kv[1], kv[0]))[0]

def pick_winning_subfield(subscores: dict) -> str:
    if not subscores:
        return ""
    return max(subscores.items(), key=lambda kv: (kv[1], kv[0]))[0]

# ---------- views ----------
@require_http_methods(["GET"])
def start(request):
    session = AssessmentSession.objects.create()
    return redirect("assessments:stage1_uniform", session_id=session.pk)

@require_http_methods(["GET", "POST"])
def stage1_uniform(request, session_id):
    session = get_object_or_404(AssessmentSession, pk=session_id)
    FormClass = _build_dynamic_form(STAGE1_UNIFORM)
    if request.method == "POST":
        form = FormClass(request.POST)
        if form.is_valid():
            session.stage1_uniform_answers = form.cleaned_data
            session.stage1_scores = score_stage1_uniform(form.cleaned_data)
            session.save()
            return redirect("assessments:stage1_pathspecific", session_id=session.pk)
    else:
        form = FormClass()
    return render(request, "assessments/stage1_uniform.html", {"form": form, "session": session})

@require_http_methods(["GET", "POST"])
def stage1_pathspecific(request, session_id):
    session = get_object_or_404(AssessmentSession, pk=session_id)
    base_scores = session.stage1_scores or {}
    top2 = pick_top_paths(base_scores, n=2)

    questions = []
    for p in top2:
        questions.extend(PATH_SPECIFIC[p])
    FormClass = _build_dynamic_form(questions)

    if request.method == "POST":
        form = FormClass(request.POST)
        if form.is_valid():
            answers = form.cleaned_data
            session.stage1_path_specific_answers = answers
            refinements = {p: score_path_specific(p, answers) for p in top2}
            session.path_specific_scores = {p: sum(v.values()) for p, v in refinements.items()}
            session.winning_path = choose_winning_path(base_scores, refinements)
            session.save()
            return redirect("assessments:stage2_subfields", session_id=session.pk)
    else:
        form = FormClass()

    return render(
        request,
        "assessments/stage1_pathspecific.html",
        {"form": form, "session": session, "top_paths": top2, "base_scores": base_scores},
    )

@require_http_methods(["GET", "POST"])
def stage2_subfields(request, session_id):
    session = get_object_or_404(AssessmentSession, pk=session_id)
    if not session.winning_path:
        return redirect("assessments:stage1_uniform", session_id=session.pk)

    qs = SUBFIELD_QUESTION_SETS[session.winning_path]
    FormClass = _build_dynamic_form(qs)

    if request.method == "POST":
        form = FormClass(request.POST)
        if form.is_valid():
            answers = form.cleaned_data
            session.stage2_subfield_answers = answers
            subscores = score_path_specific(session.winning_path, answers)
            session.subfield_scores = subscores
            session.winning_subfield = pick_winning_subfield(subscores)
            session.save()
            return redirect("assessments:results", session_id=session.pk)
    else:
        form = FormClass()

    return render(
        request,
        "assessments/stage2_subfields.html",
        {"form": form, "session": session, "path": session.winning_path},
    )

@require_http_methods(["GET"])
def results(request, session_id):
    session = get_object_or_404(AssessmentSession, pk=session_id)

    stage1 = session.stage1_scores or {}
    refine = session.path_specific_scores or {}
    sub = session.subfield_scores or {}

    def sort_items(d):
        return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))
    
    def as_pct_list(d):
        total = sum(d.values()) or 1 # avoid divide by zero
        return [
            {"name": k, "score": v, "pct": round(v * 100 / total, 1)}
            for k, v in sort_items(d)
        ]

    stage1_list = sort_items(stage1)
    refine_list = sort_items(refine)
    sub_list = sort_items(sub)

    ctx = {
        "session": session,
        "winning_path": session.winning_path or "—",
        "winning_subfield": session.winning_subfield or "—",
        
        # tables
        "stage1_list": stage1_list,
        "refine_list": refine_list,
        "sub_list": sub_list,

        # progress bars
        "stage1_bars": as_pct_list(stage1),
        "refine_bars": as_pct_list(refine),
        "sub_bars": as_pct_list(sub),
    }

    return render(request, "assessments/results.html", ctx)