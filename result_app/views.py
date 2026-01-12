from django.shortcuts import render
from .models import StudentResult


def calculate(m1,m2,m3):
    total = m1+m2+m3
    per = total/3

    if per>=90:
        grade="A+"
    elif per>=75:
        grade="A"
    elif per>=60:
        grade="B"
    elif per>=40:
        grade="C"
    else:
        grade="F"

    return total,per,grade


from django.db import IntegrityError

def add_result(request):
    if request.method=="POST":
        r = request.POST['roll']
        n = request.POST['name']
        m1 = int(request.POST['sub1'])
        m2 = int(request.POST['sub2'])
        m3 = int(request.POST['sub3'])

        total,per,grade = calculate(m1,m2,m3)

        try:
            StudentResult.objects.create(
                roll=r,
                name=n,
                sub1=m1,
                sub2=m2,
                sub3=m3,
                total=total,
                percentage=per,
                grade=grade
            )
            return render(request,"success.html",{"grade":grade,"roll":r})

        except IntegrityError:
            return render(request,"add.html",{"error":"This Roll Number already exists!"})

    return render(request,"add.html")
def marksheet(request, roll):
    s = StudentResult.objects.get(roll=roll)
    return render(request, 'marksheet.html', {'s': s})


# Create your views here.
