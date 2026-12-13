import json
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import csrf_protect
from .models import Task


def serialize_task(task):
    return {
        "id": task.id,
        "title": task.title,
        "completed": task.completed,
        "created_at": task.created_at.isoformat(),
    }


def taskboard_page(request):
    get_token(request)
    return render(request, "taskboard/index.html")


@csrf_protect
def tasks_collection_api(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        return JsonResponse(
            {"tasks": [serialize_task(t) for t in tasks]},
            status=200,
        )

    if request.method == "POST":
        try:
            payload = json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return JsonResponse({"error": "Niepoprawny format JSON."}, status=400)

        raw_title = payload.get("title")
        if not isinstance(raw_title, str) or not raw_title.strip():
            return JsonResponse(
                {"error": "Treść zadania nie może być pusta."},
                status=400,
            )

        completed = bool(payload.get("completed", False))
        task = Task.objects.create(title=raw_title.strip(), completed=completed)
        return JsonResponse(serialize_task(task), status=201)

    return JsonResponse({"error": "Niedozwolona metoda HTTP."}, status=405)


@csrf_protect
def task_detail_api(request, task_id):
    if request.method == "PATCH":
        task = get_object_or_404(Task, pk=task_id)
        try:
            payload = json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return JsonResponse({"error": "Niepoprawny format JSON."}, status=400)

        if "completed" in payload:
            if not isinstance(payload["completed"], bool):
                return JsonResponse(
                    {"error": "Pole 'completed' musi być wartością logiczną."},
                    status=400,
                )
            task.completed = payload["completed"]
        else:
            task.completed = not task.completed

        if "title" in payload:
            if not isinstance(payload["title"], str) or not payload["title"].strip():
                return JsonResponse(
                    {"error": "Treść zadania nie może być pusta."},
                    status=400,
                )
            task.title = payload["title"].strip()

        task.save()
        return JsonResponse(serialize_task(task), status=200)

    if request.method == "DELETE":
        task = get_object_or_404(Task, pk=task_id)
        task.delete()
        return JsonResponse({"deleted": True, "id": task_id}, status=200)

    return JsonResponse({"error": "Niedozwolona metoda HTTP."}, status=405)