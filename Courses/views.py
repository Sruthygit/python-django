from django.shortcuts import render,redirect
from .models import Course
from .forms import CourseForm

def home(request):
    return render(request,"base.html")

def add_course(request):
    if request.method=="POST":
        form=CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('View courses')
        else:
            form=CourseForm()
            return render(request,'courses/add_course.html',{'form':form})

def view_courses(request):
    courses=Course.objects.all()
    return render(request,'courses/view_courses.html',{'courses':courses})
