from django.core.management.base import BaseCommand
from corp_portal.employees.models import Department
import random


class Command(BaseCommand):
    """
    Create 3 root departments and 22 descendant departments. Max depth 5.
    """

    def handle(self, *args, **kwargs):
        self.stdout.write("Deleting old departments...")
        Department.objects.all().delete()

        total_departments = 25
        root_count = 3
        max_depth = 5

        departments = []

        for i in range(1, root_count + 1):
            dept = Department.objects.create(name=f"Root Department {i}", parent=None)
            departments.append((dept, 1))

        for i in range(root_count + 1, total_departments + 1):
            possible_parents = [d for d, depth in departments if depth < max_depth]
            if not possible_parents:
                parent = None
                depth = 1
            else:
                parent = random.choice(possible_parents)
                parent_depth = next(depth for d, depth in departments if d == parent)
                depth = parent_depth + 1

            dept = Department.objects.create(name=f"Department {i}", parent=parent)
            departments.append((dept, depth))

        self.stdout.write(self.style.SUCCESS(
            f"{len(departments)} departments created (roots: {root_count}, max depth: {max_depth})"
        ))
