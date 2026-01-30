from django.shortcuts import render
from django.core.paginator import Paginator, EmptyPage
from django.http import JsonResponse, request
from .models import Employee, Department


def department_tree(request):
    departments = Department.objects.get_cached_trees()
    return render(
        request,
        'employees/department_tree.html',
        {'departments': departments}
    )

def department_employees(request: request, department_id: int) -> JsonResponse:

    per_page = 30
    page_param = request.GET.get('page', '1')
    try:
        page_number = int(page_param)
        if page_number < 1:
            page_number = 1
    except (ValueError, TypeError):
        page_number = 1

    qs = Employee.objects.filter(
        department_id=department_id).values(
            'id', 'full_name', 'position', 'salary'
    )
    paginator = Paginator(qs, per_page)

    try:
        page = paginator.page(page_number)
    except EmptyPage:
        return JsonResponse({
            'employees': [], 
            'page': page_number, 
            'num_pages': paginator.num_pages
        })

    return JsonResponse({
        'employees': list(page.object_list),
        'page': page_number,
        'num_pages': paginator.num_pages,
    })
