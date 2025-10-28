# careerpath/views_ai.py
import os, json, logging
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Prefetch
from django.conf import settings
from openai import OpenAI
from openai import APIConnectionError, AuthenticationError, BadRequestError, RateLimitError

from .models import Field, Subfield, JobExample

log = logging.getLogger(__name__)

def get_openai_client():
    key = getattr(settings, "OPENAI_API_KEY", None) or os.getenv("OPENAI_API_KEY")
    if not key:
        # Fail gracefully so you see a clear 500 in the browser instead of a boot crash
        raise RuntimeError("OPENAI_API_KEY is not set in settings or environment.")
    return OpenAI(api_key=key)

def _catalog():
    job_qs = JobExample.objects.prefetch_related("key_skills")
    fields = []
    for f in Field.objects.all().prefetch_related("subfields", Prefetch("jobs", queryset=job_qs)):
        fields.append({
            "id": f.id, "name": f.name, "focus": f.focus,
            "subfields": [{
                "id": sf.id, "name": sf.name,
                "common_job_titles": sf.common_job_titles,
                "key_tools_skills": sf.key_tools_skills,
            } for sf in f.subfields.all()],
            "jobs": [{
                "id": j.id, "title": j.title, "description": j.description,
                "key_skills": list(j.key_skills.values_list("name", flat=True)),
                "subfield_id": j.subfield_id,
            } for j in f.jobs.all()],
        })
    return {"fields": fields}

SCHEMA = {
    "type": "object",
    "properties": {
        "top_matches": {
            "description": "Top 3–6 recommended subfields or jobs with scores and reasons.",
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "kind": {"type": "string", "enum": ["subfield", "job"]},
                    "id": {"type": "integer"},
                    "name_or_title": {"type": "string"},
                    "score": {"type": "number"},
                    "why": {"type": "string"},
                    "suggested_projects": {
                        "type": "array", "items": {"type": "string"}
                    },
                    "suggested_skills": {
                        "type": "array", "items": {"type": "string"}
                    },
                },
                "required": ["kind","id","name_or_title","score","why"]
            }
        }
    },
    "required": ["top_matches"]
}

SYSTEM = (
    "You are an expert tech-career guide. Given a user's goals, experience, and constraints, "
    "recommend subfields or job examples from the provided catalog. Prefer exact skill/title "
    "overlaps; otherwise use semantic fit. Return calibrated scores 0–100 and clear rationales. "
    "If the user is early in their journey, balance ambition with approachability."
)

@csrf_exempt
@require_POST
def recommend_career(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return JsonResponse({"error": "Bad JSON"}, status=400)

    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return JsonResponse({"error": "Missing 'prompt'."}, status=400)

    try:
        client = get_openai_client()
    except RuntimeError as e:
        return JsonResponse({"error": str(e)}, status=500)

    catalog = _catalog()
    user_blob = (
        "User description: \n" + prompt + "\n\nCareer catalog (JSON): \n" + json.dumps(catalog)[:15000]
    )

    try:
        resp = client.responses.create(
            model="gpt-4.1-mini",
            reasoning={"effort": "low"},
            input=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": [{"type": "text", "text": "User description:\n" + prompt + "\n\nCareer catalog (JSON):\n" + json.dumps(catalog)[:15000]}]}
        ],
        response_format={"type": "json_schema", "json_schema": {"name": "CareerMatches", "schema": SCHEMA}},
        )
    except AuthenticationError:
        log.exception("OpenAI auth error")
        return JsonResponse({"error": "OpenAI authentication failed."}, status=502)
    except RateLimitError:
        log.exception("OpenAI rate limit")
        return JsonResponse({"error": "OpenAI rate limited-try again"}, status=429)
    except (APIConnectionError, BadRequestError):
        log.exception("OpenAI API error")
        return JsonResponse({"error": "Unexpected AI error."}, status=500)

    try:
        payload = json.loads(resp.output[0].content[0].text)
    except Exception:
        payload = {"top_matches": [], "raw": getattr(resp, "output_text", "")}

    return JsonResponse(payload, status=200)