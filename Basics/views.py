from django.shortcuts import render

# Create your views here.
def sum(request):
    if request.method == "POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        c=a+b
        return render(request,'Basics/sum.html',{"result":c})
    else:
        return render(request,'Basics/sum.html')
def calculator(request):
    if request.method == "POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        c=request.POST.get("btn")
        if c == '+':
            result=a+b
        elif c == '-':
            result=a-b
        elif c == '*':
            result=a*b
        elif c == '/':
            result=a/b
        else:
            result=invalid
        return render(request,'Basics/calculator.html',{"result":result})
    else:
        return render(request,'Basics/calculator.html')
def largestsmallest(request):
    if request.method == "POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        c=int(request.POST.get("num3"))
        if a>b and a>c:
            large=a
        elif b>c and b>a:
            large=b
        else:
            large=c
        if a<b and a<c:
            small=a
        elif b<c and b<a:
            small=b
        else:
            small=c
        return render(request,'Basics/LargestSmallest.html',{'large':large,'small':small})
    else:
        return render(request,'Basics/LargestSmallest.html') 
def rank(request):
    if request.method == "POST":
        fname=request.POST.get("fname")
        lname=request.POST.get("lname")
        rollno=request.POST.get("rno")
        department=request.POST.get("dept")
        Mark1=int(request.POST.get("m1"))
        Mark2=int(request.POST.get("m2"))
        Mark3=int(request.POST.get("m3"))   
        c=fname+lname
        d=rollno
        e=department
        f=Mark1+Mark2+Mark3
        if f > 85:
            grade="excellent"
        elif f > 55:
            grade="good"
        elif f > 35:
            grade="improved"
        else:
            grade="bad"
        g=f/100*100
        return render(request,'Basics/Rank.html',{"fullname":c,"rollno":d,"dept":e,"totmark":f,"grade":grade,"percent":g})
    else:
        return render(request,'Basics/Rank.html')

