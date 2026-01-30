from django.contrib import admin
from .models import Department, Employee
from mptt.admin import DraggableMPTTAdmin


@admin.register(Department)
class DepartmentAdmin(DraggableMPTTAdmin):
    mptt_indent_field = "name"
    list_display = ('tree_actions', 'indented_title', 'name', 'parent')
    list_display_links = ('indented_title',)
    search_fields = ('name',)


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name',
                    'position',
                    'department',
                    'hire_date',
                    'salary')
    list_filter = ('department', 'position')
    search_fields = ('full_name', )
