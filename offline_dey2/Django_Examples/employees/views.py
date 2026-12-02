from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.
from django.http import HttpResponse


def home(request):

    return HttpResponse("Welcome to Django Application functions")

from django.views import View
from django.http import HttpResponse


class WelcomeView(View):

    def get(self, request):

        return HttpResponse(
            "Welcome to Class-Based View"
        )


def get_employee(request, employee_id):

    return HttpResponse(
        f"Employee ID is {employee_id}"
    )

def search_employee(request):

    name = request.GET.get("name", "Guest")

    department = request.GET.get(
        "department", "IT"
    )

    return HttpResponse(
        f"Name: {name}, Department: {department}"
    )




def employee_details(request):

    employee = {
        "id": 101,
        "name": "Rahul",
        "salary": 75000,
        "department": "IT"
    }

    return JsonResponse(employee)

from django.shortcuts import render


def home_page(request):

    return render(
        request,
        'employees/home.html'
    )

def employee_profile(request):

    context = {
        "name": "Rahul",
        "salary": 75000,
        "department": "IT"
    }

    return render(
        request,
        'employees/profile.html',
        context
    )
