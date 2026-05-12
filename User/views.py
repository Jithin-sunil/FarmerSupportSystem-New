from django.shortcuts import render,redirect
from Guest.models import *
from User.models import *
# Create your views here.

def logout(request):
    del request.session['uid']
    return redirect("Guest:Login")

def editprofie(request):
    userdata=tbl_userregistration.objects.get(id=request.session['uid'])
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        userdata.user_name=name
        userdata.user_email=email
        userdata.user_contact=contact
        userdata.user_address=address
        userdata.save()
        return render(request,'User/EditProfile.html',{'userdata':userdata})
    else:
        return render(request,'User/EditProfile.html',{'userdata':userdata})
def myprofile(request):
    userdata=tbl_userregistration.objects.get(id=request.session['uid'])
    return render(request,'User/MyProfile.html',{'userdata':userdata})

def ChangePassword(request):
    userdata=tbl_userregistration.objects.get(id=request.session['uid'])
    currentpassword=userdata.user_password
    if request.method == "POST":
        oldpaasword=request.POST.get("txt_oldpassword")
        newpassword=request.POST.get("txt_newpassword")
        retypepassword=request.POST.get("txt_retypepassword")
        if oldpaasword == userdata.user_password:
            if newpassword == retypepassword:
                userdata.user_password=newpassword
                userdata.save()
                return render(request,'User/ChangePassword.html',{'msg':"Password Updated.."})
            else:
                return render(request,'User/ChangePassword.html',{'msg':"Password does not match"})
        else:
            return render(request,'User/ChangePassword.html',{'msg':"Incorrect Password",})
    else:
            return render(request,'User/ChangePassword.html')
            
def HomePage(request):
    userdata=tbl_userregistration.objects.get(id=request.session['uid'])
    return render(request,'User/HomePage.html',{'userdata':userdata})
def ajaxplace(request):
    districtid=tbl_district.objects.get(id=request.GET.get("did"))
    placedata=tbl_place.objects.filter(district=districtid)
    return render(request,"Guest/AjaxPlace.html",{"placedata":placedata})
def complaint(request):
    userdata=tbl_userregistration.objects.get(id=request.session['uid'])
    comdata=tbl_complaint.objects.all()
    if request.method == "POST":
        a=request.POST.get("txt_title")
        b=request.POST.get("txt_content")
        tbl_complaint.objects.create(complaint_title=a,complaint_content=b,user_id=userdata)
        return render(request,'User/Complaint.html',{'msg':"Data inserted",'comdata':comdata})
    else:
        return render(request,'User/Complaint.html',{'comdata':comdata})
    return render(request,'User/Complaint.html')

    
