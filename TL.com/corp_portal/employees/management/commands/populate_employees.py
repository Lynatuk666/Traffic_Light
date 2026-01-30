from django.core.management.base import BaseCommand
from corp_portal.employees.models import Department, Employee
from faker import Faker
import random

fake = Faker()


class Command(BaseCommand):
    """
    Populate employees.
    """

    def add_arguments(self, parser):
        parser.add_argument(
            '--total',
            type=int,
            default=50000,
            help='Total number of employees to create (default: 50000)'
        )
        parser.add_argument(
            '--batch-size',
            type=int,
            default=1000,
            help='Bulk create batch size (default: 1000)'
        )

    def handle(self, *args, **options):
        """
        Populate employees. Root departments get at most 10 employees each by default.
        """
        total = options['total']
        batch_size = options['batch_size']

        self.stdout.write("Deleting old employees...")
        Employee.objects.all().delete()

        all_departments = list(Department.objects.all())
        root_departments = [d for d in all_departments if d.parent is None]
        non_root_departments = [d for d in all_departments if d.parent is not None]

        if not all_departments:
            self.stdout.write(self.style.ERROR("No departments found. Run create_departments first."))
            return

        created = 0
        to_create_batches = []
        max_root_per_dept = 10
        for root in root_departments:
            if created >= total:
                break
            count = min(max_root_per_dept, total - created)
            for _ in range(count):
                hire_date = fake.date_between(start_date='-10y', end_date='today')
                to_create_batches.append(Employee(
                    full_name=fake.name(),
                    position=fake.job(),
                    hire_date=hire_date,
                    salary=round(random.uniform(30000, 200000), 2),
                    department=root
                ))
            created += count
            if len(to_create_batches) >= batch_size:
                Employee.objects.bulk_create(to_create_batches, batch_size)
                to_create_batches = []
                self.stdout.write(self.style.SUCCESS(f"{created} employees created"))

        target_departments = non_root_departments or all_departments
        if not target_departments:
            self.stdout.write(self.style.ERROR("No departments available to assign remaining employees."))
            return

        while created < total:
            remaining = total - created
            current_batch_size = min(batch_size, remaining)
            batch = []
            for _ in range(current_batch_size):
                hire_date = fake.date_between(start_date='-10y', end_date='today')
                dept = random.choice(target_departments)
                batch.append(Employee(
                    full_name=fake.name(),
                    position=fake.job(),
                    hire_date=hire_date,
                    salary=round(random.uniform(30000, 200000), 2),
                    department=dept
                ))
            Employee.objects.bulk_create(batch, batch_size)
            created += len(batch)
            self.stdout.write(self.style.SUCCESS(f"{created} employees created"))

        if to_create_batches:
            Employee.objects.bulk_create(to_create_batches, batch_size)
            self.stdout.write(self.style.SUCCESS(f"{created} root employees created"))

        self.stdout.write(self.style.SUCCESS(f"Finished: {created} employees in database"))
