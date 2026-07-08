from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Student
from .forms import CourseForm, StudentForm


# ---------------- Home ----------------
def home(request):
    context = {
        'student_count': Student.objects.count(),
        'course_count': Course.objects.count(),
    }
    return render(request, 'home.html', context)


# ---------------- Course ----------------

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})


def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()

    return render(request, 'form.html', {'form': form})


def course_update(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)

    return render(request, 'form.html', {'form': form})


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list')


# ---------------- Student ----------------

def student_list(request):

    students = Student.objects.all()

    # Search by Student Name or Course Name
    search = request.GET.get('search')
    if search:
        students = students.filter(name__icontains=search) | \
                   students.filter(course__course_name__icontains=search)

    # Filter by Course
    course_id = request.GET.get('course')
    if course_id:
        students = students.filter(course_id=course_id)

    courses = Course.objects.all()

    context = {
        'students': students,
        'courses': courses,
    }

    return render(request, 'student_list.html', context)


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'form.html', {'form': form})


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'form.html', {'form': form})


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')



    


