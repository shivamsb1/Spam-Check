import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from . import ml

MAX_CHARS = 20_000
NO_MODEL = "The model is not trained yet. Run: python train.py"

def home(request):
    text, result, error = "", None, ""
    if request.method == "POST":
        text = request.POST.get("message", "").strip()
        if not 0 < len(text) <= MAX_CHARS:
            error = "Paste a message of up to 20,000 characters."
        else:
            try:
                result = ml.classify(text)
            except FileNotFoundError:
                error = NO_MODEL
    return render(request, "home.html", {"text": text, "result": result, "error": error})

def performance(request):
    try:
        return render(request, "performance.html", {"m": ml.load()["metrics"]})
    except FileNotFoundError:
        return render(request, "performance.html", {"error": NO_MODEL})

@csrf_exempt  # stateless: nothing is stored
@require_POST
def api(request):
    try:
        text = json.loads(request.body)["message"].strip()
    except (ValueError, KeyError, TypeError, AttributeError):
        return JsonResponse({"error": 'Send JSON like {"message": "..."}'}, status=400)
    if not 0 < len(text) <= MAX_CHARS:
        return JsonResponse({"error": "Message must be 1 to 20000 characters."}, status=400)
    try:
        return JsonResponse(ml.classify(text))
    except FileNotFoundError:
        return JsonResponse({"error": NO_MODEL}, status=503)
