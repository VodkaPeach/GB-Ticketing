import requests
import json
import datetime
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from todo.models import TaskPart
from todo.models import Task, IssuedPart

INVENTREE_URL = "http://localhost:8000/api/"
INVENTREE_USERNAME = "youruser"
INVENTREE_PASSWORD = "yourpassword"

def get_inventree_token():
    response = requests.get(
        f"{INVENTREE_URL}user/token/",
        auth=(INVENTREE_USERNAME, INVENTREE_PASSWORD)
    )
    return response.json().get("token")

def inventree_part_search(request):
    q = request.GET.get("q", "")
    token = get_inventree_token()
    headers = {"Authorization": f"Token {token}"}
    r = requests.get(f"{INVENTREE_URL}part/", params={"search": q}, headers=headers)
    return JsonResponse({"results": r.json()})

@require_POST
def add_task_part(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    data = json.loads(request.body)

    part_id = data["part_id"]
    quantity = float(data["quantity"])

    # Try to find an existing entry
    part, created = TaskPart.objects.get_or_create(
        task=task,
        part_id=part_id,
        defaults={
            "part_name": data.get("name", ""),
            "description": data.get("description", ""),
            "available_stock": data.get("available_stock", 0),
            "quantity_needed": quantity,
            "location":data.get("location",""),
        }
    )
    if not created:
        if part.quantity_needed + quantity > part.available_stock:
            print(part.quantity_needed, quantity, part.available_stock)
            return JsonResponse({"error": "quantity exceeded available stock"}, status=403)
        part.quantity_needed += quantity
        part.save()

    return JsonResponse({"status": "ok", "updated": not created})

def get_task_parts(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    parts = task.parts.all()
    return JsonResponse({
        "parts": [
            {
                "id": p.id,
                "part_id": p.part_id,
                "location": p.location,
                "part_name": p.part_name,
                "description": p.description,
                "available_stock": float(p.available_stock),
                "quantity_needed": float(p.quantity_needed),
            } for p in parts
        ]
    })

def get_task_parts_history(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    issue_record = task.issued_parts.all()
    return JsonResponse({
        "record": [
            {
                "part_id": i.part_id,
                "part_name": i.part_name,
                "description": i.description,
                "quantity": i.quantity,
                "issued_at": i.issued_at.isoformat(),
                "issued_by": i.issued_by.username,
            } for i in issue_record
        ]
    })


@require_POST
def delete_task_part(request, task_id, part_id):
    part = get_object_or_404(TaskPart, id=part_id, task_id=task_id)
    part.delete()
    return JsonResponse({"status": "deleted"})

def get_stock_id(request, task_id):
    stock_id = []
    task = get_object_or_404(Task, id=task_id)
    task_parts = task.parts.all()
    part_ids = [p.part_id for p in task_parts]
    id_str = ",".join(map(str, part_ids))
    if task_parts.exists():
        headers = {
            'Authorization': 'Token inv-0d14c042de1a6519be4456759b476c968e5d8334-20250423',
        }
        response = requests.get(f'{INVENTREE_URL}stock/', params={"part__in": id_str}, headers=headers)
        data = response.json()  # This is now the parsed list of stock items
        if data:
            for s in data:
                stock_id.append({"id": s['pk'], "qty": s['quantity']})
            for p in task_parts:
                record = IssuedPart.objects.create(
                    task=task, 
                    part_id=p.part_id, 
                    part_name=p.part_name,
                    description = p.description,
                    quantity = p.quantity_needed,
                    issued_by = request.user
                )
                p.delete()
    return stock_id


@require_POST
def issue_task_parts(request, task_id):
    # assume there there is no input mistake before this step.
    task = get_object_or_404(Task, id=task_id)
    stocks = get_stock_id(request, task_id=task_id)
    payload = json.dumps({
    "items": [
        {
        "pk": s["id"],
        "quantity": s["qty"]
        } for s in stocks
    ],
    "notes": f'{task.title}'
    })
    headers = {
        'Authorization': 'Token inv-0d14c042de1a6519be4456759b476c968e5d8334-20250423',
        'Content-Type': 'application/json'
    }

    response = requests.request("POST", f'{INVENTREE_URL}stock/remove/', headers=headers, data=payload)


    return JsonResponse({"status": "ok"})