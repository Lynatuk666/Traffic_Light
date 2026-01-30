# corp_portal/employees/utils.py
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.http import JsonResponse

PAGINATION_PER_PAGE = 30

def get_page_number(request, default=1) -> int:
    """Валидация и получение номера страницы из запроса"""
    page_param = request.GET.get('page', str(default))
    try:
        page_number = int(page_param)
        return max(1, page_number)
    except (ValueError, TypeError):
        return default

def paginate_queryset(queryset, page_number:int, per_page=PAGINATION_PER_PAGE) -> dict:
    """Пагинация queryset c обработкой ошибок"""
    paginator = Paginator(queryset, per_page)
    try:
        page = paginator.page(page_number)
        return {
            'page': page,
            'num_pages': paginator.num_pages,
        }
    except (EmptyPage, InvalidPage):
        return {
            'page': None,
            'num_pages': paginator.num_pages,
        }

def json_paginated_response(page, data_key='items', data=None) -> JsonResponse:
    """Создание JSON ответа c пагинацией"""
    if page is None or page.has_error:
        return JsonResponse({
            data_key: [],
            'page': 1,
            'num_pages': page.num_pages if page else 0
        })
    
    return JsonResponse({
        data_key: list(page.object_list) if data is None else data,
        'page': page.number,
        'num_pages': page.paginator.num_pages,
    })