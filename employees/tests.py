from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Employee
from departments.models import Department

class EmployeeAPITests(APITestCase):
    def setUp(self):
        self.department = Department.objects.create(name='Engineering')
        self.employee_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com',
            'department': self.department,
        }
        self.employee = Employee.objects.create(**self.employee_data)
        self.url = '/api/employees/'

    def test_create_employee(self):
        """
        Ensure we can create a new employee object.
        """
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane.smith@example.com',
            'department': self.department.id,
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 2)
        self.assertEqual(Employee.objects.get(email='jane.smith@example.com').first_name, 'Jane')

    def test_get_employee_list(self):
        """
        Ensure we can retrieve the list of employees.
        """
        response = self.client.get(self.url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['email'], self.employee.email)
        
    def test_get_employee_detail(self):
        """
        Ensure we can retrieve a single employee.
        """
        detail_url = f'{self.url}{self.employee.id}/'
        response = self.client.get(detail_url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['first_name'], self.employee.first_name)
