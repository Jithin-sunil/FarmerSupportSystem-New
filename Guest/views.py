from django.shortcuts import render,redirect
from Administrator.models import *
from Guest.models import *
from User.models import *
from Farmer.models import *
from AgricultureOfficer.models import *
from django.conf import settings
from django.core.mail import send_mail
import random

# Create your views here.
def login(request):
    if request.method == "POST":
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        admincount=tbl_adminregistration.objects.filter(admin_email=email,admin_password=password).count()
        usercount=tbl_userregistration.objects.filter(user_email=email,user_password=password).count()
        farmcount=tbl_farmerreg.objects.filter(farmer_email=email,farmer_password=password).count()
        officercount=tbl_agricultureofficer.objects.filter(officer_email=email,officer_password=password).count()
        if admincount > 0:
            admin=tbl_adminregistration.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admin.id
            return redirect("Administrator:homepage")
        elif usercount > 0:
            user=tbl_userregistration.objects.get(user_email=email,user_password=password)
            request.session['uid']=user.id
            return redirect("User:HomePage")
        elif farmcount > 0:
            farm=tbl_farmerreg.objects.get(farmer_email=email,farmer_password=password)
            request.session['fid']=farm.id
            return redirect("Farmer:homepage")
        elif officercount > 0:
            officer=tbl_agricultureofficer.objects.get(officer_email=email,officer_password=password)
            if officer.officer_status == 0:
                return render(request,'Guest/Login.html',{"msg":"account is pending"})
            elif officer.officer_status == 2:
                return render(request,'Guest/Login.html',{"msg":"account is rejected"})
            request.session['oid']=officer.id
            return redirect("AgricultureOfficer:homepage")
        else:
            return render(request,'Guest/Login.html', {"msg":"Invalid Email or Password"})
    return render(request,'Guest/Login.html')
def userregistration(request):
    districtdata=tbl_district.objects.all()
    userdata=tbl_userregistration.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        dob=request.POST.get("txt_date")
        photo=request.FILES.get("txt_photo")
        proof=request.FILES.get("txt_proof")
        place=tbl_place.objects.get(id=request.POST.get("txt_place"))
        password=request.POST.get("txt_password")
        usercount=tbl_userregistration.objects.filter(user_email=email).count()
        if usercount > 0:
           return render(request,'Guest/UserRegistration.html',{'msg':"Data Already Exist"}) 
        else:
            tbl_userregistration.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_dob=dob,user_photo=photo,user_proof=proof,user_place=place,user_password=password)
            userdata=tbl_userregistration.objects.all()
            return render(request,'Guest/UserRegistration.html',{'msg':"Data Inserted","userdata":userdata,"districtdata":districtdata})
    else:
        return render(request,'Guest/UserRegistration.html',{"districtdata":districtdata,"userdata":userdata})
def ajaxplace(request):
    districtid=tbl_district.objects.get(id=request.GET.get("did"))
    placedata=tbl_place.objects.filter(district=districtid)
    return render(request,"Guest/AjaxPlace.html",{"placedata":placedata})
def farmreg(request):
    districtdata=tbl_district.objects.all()
    farmdata=tbl_farmerreg.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        photo=request.FILES.get("txt_photo")
        place=tbl_place.objects.get(id=request.POST.get("txt_place"))
        password=request.POST.get("txt_password")
        tbl_farmerreg.objects.create(farmer_name=name,farmer_email=email,farmer_contact=contact,farmer_address=address,farmer_photo=photo,farmer_place=place,farmer_password=password)
        farmdata=tbl_farmerreg.objects.all()
        return render(request,'Guest/FarmerReg.html',{'msg':"Data Inserted","farmdata":farmdata,"districtdata":districtdata})
    else:
        return render(request,'Guest/FarmerReg.html',{"districtdata":districtdata,"farmdata":farmdata})
def agricultureofficer(request):
    districtdata=tbl_district.objects.all()
    officerdata=tbl_agricultureofficer.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        photo=request.FILES.get("txt_photo")
        proof=request.FILES.get("txt_proof")
        place=tbl_place.objects.get(id=request.POST.get("txt_place"))
        password=request.POST.get("txt_password")
        tbl_agricultureofficer.objects.create(officer_name=name,officer_email=email,officer_contact=contact,officer_address=address,officer_photo=photo,officer_proof=proof,officer_place=place,officer_password=password)
        officerdata=tbl_agricultureofficer.objects.all()
        return render(request,'Guest/AgricultureOfficer.html',{'msg':"Data Inserted","officerdata":officerdata,"districtdata":districtdata})
    else:
        return render(request,'Guest/AgricultureOfficer.html',{"districtdata":districtdata,"officerdata":officerdata})

def index(request):
    return render(request,'Guest/Index.html')

def forgotpassword(request):
    if request.method == "POST":
        a=request.POST.get("txt_email")
    #     farmer=tbl_farmerreg.objects.get(farmer_email=a)
    #     officer=tbl_agricultureofficer.objects.get(officer_email=a)
    #     user=tbl_userregistration.objects.get(user_email=a)
    #     admin=tbl_adminregistration.objects.get(admin_email=a)
    #     otp=random.randint(111111,999999)
    #     request.session['otp']=otp
    #     request.session['fid']=farmer.id
    #     request.session['oid']=officer.id
    #     request.session['uid']=user.id
    #     request.session['aid']=admin.id
        # send_mail(
        #     "Forgot password Otp ",
        #     "\r Hello \r" + str(otp) + "\r the recovery otp \r",

        # settings.EMAIL_HOST_USER,
        # [a],
        # )
    #     return redirect('Guest:otp')
    # else:
    #     return render(request,'Guest/ForgotPassword.html')
        usercount=tbl_userregistration.objects.filter(user_email=a).count()
        farmcount=tbl_farmerreg.objects.filter(farmer_email=a).count()
        officercount=tbl_agricultureofficer.objects.filter(officer_email=a).count()
        otp=random.randint(111111,999999)
        request.session['otp']=otp
        if usercount > 0:
            user=tbl_userregistration.objects.get(user_email=a)
            request.session['uid']=user.id
            send_mail(
            "Forgot password Otp ",
            "\r Hello \r" + str(otp) + "\r the recovery otp \r",

            settings.EMAIL_HOST_USER,
            [a],
            )
            return redirect("Guest:otp")
        elif farmcount > 0:
            farm=tbl_farmerreg.objects.get(farmer_email=a)
            request.session['fid']=farm.id
            send_mail(
            "Forgot password Otp ",
            "\r Hello \r" + str(otp) + "\r the recovery otp \r",

            settings.EMAIL_HOST_USER,
            [a],
            )
            return redirect("Guest:otp")
        elif officercount > 0:
            officer=tbl_agricultureofficer.objects.get(officer_email=a)
            send_mail(
            "Forgot password Otp ",
            "\r Hello \r" + str(otp) + "\r the recovery otp \r",

            settings.EMAIL_HOST_USER,
            [a],
            )
            if officer.officer_status == 0:
                return render(request,'Guest/ForgotPassword.html',{"msg":"account is pending"})
            elif officer.officer_status == 2:
                return render(request,'Guest/ForgotPassword.html',{"msg":"account is rejected"})
            request.session['oid']=officer.id
            return redirect("Guest:otp")
        else:
            return render(request,'Guest/ForgotPassword.html')
    return render(request,'Guest/ForgotPassword.html')
    
def otp(request):
    if request.method == "POST":
        int_otp=int(request.POST.get("txt_otp"))
        if int_otp ==  request.session['otp']:
            return redirect("Guest:newpassword")
        else:
            return render(request,'Guest/otp.html',{'msg':"the give otp is not matching"})

    return render(request,'Guest/OTP.html')

def newpassword(request):
    if request.method == "POST":
        newpass=request.POST.get("txt_new")
        confirmpass=request.POST.get("txt_confirm")
        if newpass == confirmpass:
            if 'fid' in request.session:
                farmer=tbl_farmerreg.objects.get(id=request.session['fid'])
                farmer.farmer_password = newpass
                farmer.save()
            elif 'uid' in request.session:
                user=tbl_userregistration.objects.get(id=request.session['uid'])
                user.user_password = newpass
                user.save()
            elif 'oid' in request.session:
                officer=tbl_agricultureofficer.objects.get(id=request.session['oid'])
                officer.officer_password = newpass
                officer.save()
            return render(request,'Guest/NewPassword.html',{'msg':"the password updated"})
        else:
            return render(request,'Guest/NewPassword.html',{'msg2':"the password is mismatched"})

    return render(request,'Guest/NewPassword.html')

