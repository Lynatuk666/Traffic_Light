from turtle import reset
from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage
from django.http import JsonResponse, request
from .models import Employee, Department
from .utils import get_page_number, paginate_queryset, json_paginated_response


def department_tree(request):
    departments = Department.objects.get_cached_trees()
    return render(
        request,
        'employees/department_tree.html',
        {'departments': departments}
    )

def department_employees(request: request, department_id: int) -> JsonResponse:

    page_number = get_page_number(request)

    qs = Employee.objects.filter(
        department_id=department_id).values(
            'id', 'full_name', 'position', 'salary'
    )
    result = paginate_queryset(qs, page_number, per_page=30)


    return json_paginated_response(
        page=result['page_number'], 
        data_key='employees', 
        data=list(result['page'].object_list)
    )
