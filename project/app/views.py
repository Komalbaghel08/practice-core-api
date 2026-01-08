from django.http import JsonResponse
from .models import Employee
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def employee_view(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Employee.objects.create(
            emp_name=data.get("emp_name"),
            emp_code=data.get("emp_code"),
            emp_dep=data.get("emp_dep")
        )
        return JsonResponse({"message": "Employee added successfully"})

    elif request.method == "GET":
        employees = Employee.objects.all()
        data = []
        for emp in employees:
            data.append({
                "emp_name": emp.emp_name,
                "emp_code": emp.emp_code,
                "emp_dep": emp.emp_dep
            })
        return JsonResponse(data, safe=False)


    elif request.method == "PATCH":
        data = json.loads(request.body)
        emp_code = data.get("emp_code")
        if not emp_code:
            return JsonResponse({"error": "emp_code is required for update"}, status=400)
        try:
            emp = Employee.objects.get(emp_code=emp_code)
            if "emp_name" in data:
                emp.emp_name = data["emp_name"]
            if "emp_dep" in data:
                emp.emp_dep = data["emp_dep"]
            emp.save()
            return JsonResponse({"message": "Employee updated successfully"})
        except Employee.DoesNotExist:
            return JsonResponse({"error": "Employee not found"}, status=404)

    elif request.method == "PUT":
        data = json.loads(request.body)
        emp_code = data.get("emp_code")
        if not emp_code:
            return JsonResponse({"error": "emp_code is required for update"}, status=400)
        try:
            emp = Employee.objects.get(emp_code=emp_code)
            if not all(k in data for k in ("emp_name", "emp_dep")):
                return JsonResponse({"error": "All fields required for PUT"}, status=400)
            
            emp.emp_name = data["emp_name"]
            emp.emp_dep = data["emp_dep"]
            emp.save()
            return JsonResponse({"message": "Employee fully updated successfully"})
        except Employee.DoesNotExist:
            return JsonResponse({"error": "Employee not found"}, status=404)
    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)
