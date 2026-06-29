from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

from departments.models import Department

class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.ForeignKey('departments.Department', on_delete=models.CASCADE, related_name='employees')
    salary = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(10000)], default=10000)
    joining_date = models.DateField(default=timezone.localdate)
    # Constraints
    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(salary__gte=10000), name='salary_min_10000'),
            models.CheckConstraint(condition=models.Q(joining_date__lte=timezone.now()), name='joining_not_future'),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_id})"
