from django.shortcuts import render, redirect
import requests
from .models import Student, Attendance
from .forms import StudentForm, AttendanceForm
from django.db.models import Count
from .models import Attendance
from datetime import datetime
# Create your views here.

def home(request):
    return render(request, 'home.html')

def add_student(request):
    form = StudentForm()

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'add_student.html', {'form': form})


def mark_attendance(request):
    form = AttendanceForm()

    if request.method == "POST":
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'mark_attendance.html', {'form': form})


def attendance_report(request, student_id):
    url = f"http://127.0.0.1:8001/attendance/{student_id}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

    except Exception as e:
        data = {
            "error": str(e),
            "message": "FastAPI not reachable or returned invalid response"
        }

    return render(request, 'attendance_report.html', {'data': data})

from .models import Student

def search_students(request):
    query = request.GET.get('q')
    students = Student.objects.all()

    if query:
        students = students.filter(name__icontains=query) | students.filter(roll_number__icontains=query)

    return render(request, 'search.html', {'students': students})

def monthly_report(request):
    month = request.GET.get('month', datetime.now().month)

    data = Attendance.objects.filter(date__month=month)

    report = data.values('student__name').annotate(
        total=Count('id'),
        present=Count('id', filter=models.Q(status='Present'))
    )

    return render(request, 'monthly_report.html', {'report': report})

def monthly_report(request):
    month = request.GET.get('month', datetime.now().month)

    data = Attendance.objects.filter(date__month=month)

    report = data.values('student__name').annotate(
        total=Count('id'),
        present=Count('id', filter=models.Q(status='Present'))
    )

    return render(request, 'monthly_report.html', {'report': report})


def attendance_chart(request):
    students = Student.objects.all()

    labels = []
    data = []

    for student in students:
        total = Attendance.objects.filter(student=student).count()
        present = Attendance.objects.filter(student=student, status="Present").count()

        percentage = (present / total * 100) if total > 0 else 0

        labels.append(student.name)
        data.append(round(percentage, 2))

    context = {
        "labels": labels,
        "data": data
    }

    return render(request, "attendance/chart.html", context)