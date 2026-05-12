from django.shortcuts import render,redirect
from Administrator.models import *
from Guest.models import *
from User.models import *
from Farmer.models import *
from AgricultureOfficer.models import *

# Create your views here.
def district(request):
    districtdata=tbl_district.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_district")
        districtcount=tbl_district.objects.filter(district_name=name).count()
        if districtcount > 0:
           return render(request,'Administrator/District.html',{'msg':"Data Already Exist"}) 
        else:
            tbl_district.objects.create(district_name=name)
            districtdata=tbl_district.objects.all()
            return render(request,'Administrator/District.html',{'msg':"Data Inserted",'districtdata':districtdata})
    else:  
        return render(request,'Administrator/District.html',{'districtdata':districtdata})

def Deldistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect("Administrator:district")

def Eddistrict(request,eid):
    editdata = tbl_district.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_district")
        editdata.district_name = name
        editdata.save()
        return redirect('Administrator:district')
    else:
        return render(request,'Administrator/District.html',{"editdata":editdata})

def AdminRegistration(request):
    Admindata=tbl_adminregistration.objects.all()
    if request.method == "POST":
        n1=request.POST.get("txt_name")
        n2=request.POST.get("txt_email")
        n3=request.POST.get("txt_contact")
        n4=request.POST.get("txt_password")
        tbl_adminregistration.objects.create(admin_name=n1,admin_email=n2,admin_contact=n3,admin_password=n4)
        Admindata=tbl_adminregistration.objects.all()
        return render(request,'Administrator/AdminRegistration.html',{'msg':"Data Inserted",'Admindata':Admindata})
    else:
        return render(request,'Administrator/AdminRegistration.html',{'Admindata':Admindata})

def Deladminregistration(request,did):
    tbl_adminregistration.objects.get(id=did).delete()
    return redirect("Administrator:adminregistration")

def Editadmin(request,eid):
    editdata = tbl_adminregistration.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        password=request.POST.get("txt_password")
        editdata.admin_name = name
        editdata.admin_email = email
        editdata.admin_contact = contact
        editdata.admin_password = password
        editdata.save()
    return render(request,'Administrator/AdminRegistration.html',{"editdata":editdata})

def Category(request):
    categorydata=tbl_category.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_category")
        categorycount=tbl_category.objects.filter(category_name=name).count()
        if categorycount > 0:
           return render(request,'Administrator/Category.html',{'msg':"Data Already Exist",'categorydata':categorydata}) 
        else:
            tbl_category.objects.create(category_name=name)
            categorydata=tbl_category.objects.all()
            return render(request,'Administrator/Category.html',{'msg':"Data Inserted",'categorydata':categorydata})
    else:
        return render(request,'Administrator/Category.html',{'categorydata':categorydata})

def DelCategory(request,did):
    tbl_category.objects.get(id=did).delete()
    return redirect("Administrator:Category")

def Editcategory(request,eid):
    editdata = tbl_category.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_category")
        editdata.category_name = name
        editdata.save()
        return redirect("Administrator:Category")
    else:
        return render(request,'Administrator/Category.html',{"editdata":editdata})

def subcategory(request):
    categorydata=tbl_category.objects.all()

    subcategorydata=tbl_subcategory.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_subcategory")
        categoryid=tbl_category.objects.get(id=request.POST.get("txt_ddlSubCategory"))
        tbl_subcategory.objects.create(subcategory_name=name,category=categoryid)
        subcategorydata=tbl_subcategory.objects.all()
        return render(request,'Administrator/SubCategory.html',{'msg':"Data Inserted",'subcategorydata':subcategorydata,'categorydata':categorydata})
    else:
        return render(request,'Administrator/SubCategory.html',{'subcategorydata':subcategorydata,'categorydata':categorydata})

def Delsubcategory(request,did):
    tbl_subcategory.objects.get(id=did).delete()
    return redirect("Administrator:Subcategory")

def Editsubcategory(request,eid):
    categorydata=tbl_category.objects.all()
    editdata = tbl_subcategory.objects.get(id=eid)
    if request.method == "POST":
        category=tbl_category.objects.get(id=request.POST.get("txt_ddlSubCategory"))
        name=request.POST.get("txt_subcategoryname")
        editdata.subcategory_name = name
        editdata.category=category
        editdata.save()
    return render(request,'Administrator/SubCategory.html',{"editdata":editdata,"categorydata":categorydata})

def brand(request):
    branddata=tbl_brand.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_brand")
        tbl_brand.objects.create(brand_name=name)
        branddata=tbl_brand.objects.all()
        return render(request,'Administrator/Brand.html',{'msg':"Data Inserted",'branddata':branddata})
    else:
        return render(request,'Administrator/Brand.html',{'branddata':branddata})

def Delbrand(request,did):
    tbl_brand.objects.get(id=did).delete()
    return redirect("Administrator:Brand")

def Editbrand(request,eid):
    editdata = tbl_brand.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_brandname")
        editdata.brand_name = name
        editdata.save()
    return render(request,'Administrator/Brand.html',{"editdata":editdata})

def place(request):
    districtdata=tbl_district.objects.all()
    placedata=tbl_place.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_placename")
        districtid=tbl_district.objects.get(id=request.POST.get("txt_ddlPlace"))
        tbl_place.objects.create(place_name=name,district=districtid)
        placedata=tbl_place.objects.all()
        return render(request,'Administrator/Place.html',{'msg':"Data Inserted",'placedata':placedata,'districtdata':districtdata})
    else:
        return render(request,'Administrator/Place.html',{'placedata':placedata,'districtdata':districtdata})   

def Delplace(request,did):
    tbl_place.objects.get(id=did).delete()
    return redirect("Administrator:place")

def Editplace(request,eid):
    districtdata=tbl_district.objects.all()
    editdata=tbl_place.objects.get(id=eid)
    if request.method == "POST":
        district=tbl_district.objects.get(id=request.POST.get("txt_ddlPlace"))
        name=request.POST.get("txt_placename")
        editdata.place_name = name
        editdata.district = district
        editdata.save()
        return redirect('Administrator:place')
    else:
        return render(request,'Administrator/Place.html',{"editdata":editdata,"districtdata":districtdata})

def employeeregistration(request):
    employeeregistrationdata=tbl_employeeregistration.objects.all()
    if request.method == "POST":
        n1=request.POST.get("txt_name")
        n2=request.POST.get("txt_email")
        n3=request.POST.get("txt_contact")
        n4=request.POST.get("txt_address")
        n5=request.POST.get("txt_password")
        tbl_employeeregistration.objects.create(employeeregistration_name=n1,employeeregistration_email=n2,employeeregistration_contact=n3,employeeregistration_address=n4,employeeregistration_password=n5)
        employeeregistrationdata=tbl_employeeregistration.objects.all()
        return render(request,'Administrator/EmployeeRegistration.html',{'msg':"Data Inserted",'employeeregistrationdata':employeeregistrationdata})
    else:
        return render(request,'Administrator/EmployeeRegistration.html',{'employeeregistrationdata':employeeregistrationdata})

def Delemployeeregistration(request,did):
    tbl_employeeregistration.objects.get(id=did).delete()
    return redirect("Administrator:employeeregistration")

def Editemployeeregistration(request,eid):
    editdata = tbl_employeeregistration.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        password=request.POST.get("txt_password")
        editdata.employeeregistration_name = name
        editdata.employeeregistration_email = email
        editdata.employeeregistration_contact = contact
        editdata.employeeregistration_address = address
        editdata.employeeregistration_password = password
        editdata.save()
    return render(request,'Administrator/EmployeeRegistration.html',{"editdata":editdata})

def userlist(request):
    userdata=tbl_userregistration.objects.all()
    return render(request,'Administrator/UserList.html',{'userdata':userdata})

def sellerregistration(request):
    districtdata=tbl_district.objects.all()
    sellerdata=tbl_sellerregistration.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        photo=request.FILES.get("txt_photo")
        proof=request.FILES.get("txt_proof")
        place=tbl_place.objects.get(id=request.POST.get("txt_place"))
        password=request.POST.get("txt_password")
        tbl_sellerregistration.objects.create(seller_name=name,seller_email=email,seller_contact=contact,seller_address=address,seller_photo=photo,seller_proof=proof,seller_place=place,seller_password=password)
        sellerdata=tbl_sellerregistration.objects.all()
        return render(request,'Administrator/SellerRegistration.html',{'msg':"Data Inserted","sellerdata":sellerdata,"districtdata":districtdata})
    else:
        return render(request,'Administrator/SellerRegistration.html',{"districtdata":districtdata,"sellerdata":sellerdata})
def ajaxplace(request):
    districtid=tbl_district.objects.get(id=request.GET.get("did"))
    placedata=tbl_place.objects.filter(district=districtid)
    return render(request,"Administrator/AjaxPlace.html",{"placedata":placedata})
def ajaxsubcategory(request):
    categoryid=tbl_category.objects.get(id=request.GET.get("did"))
    subcategorydata=tbl_subcategory.objects.filter(category=categoryid)
    return render(request,"Administrator/AjaxSubCategory.html",{"subcategorydata":subcategorydata})

def viewcomplaint(request):
    comdata=tbl_complaint.objects.all()
    return render(request,'Administrator/ViewComplaint.html',{'comdata':comdata})

def reply(request,cid):
    comdata=tbl_complaint.objects.get(id=cid)
    if request.method == "POST":
        content=request.POST.get("txt_content")
        comdata.complaint_reply=content
        comdata.complaint_status=1
        comdata.save()
    return render(request,'Administrator/Reply.html')

def homepage(request):
    return render(request,'Administrator/Homepage.html')

def farmerlist(request):
    farmdata=tbl_farmerreg.objects.all()
    return render(request,'Administrator/FarmerList.html',{'farmdata':farmdata})

def officerverification(request):
    officerdata=tbl_agricultureofficer.objects.all()
    return render(request,'Administrator/OfficerVerification.html',{'officerdata':officerdata})

def officerverify(request,vid):
    officerdata=tbl_agricultureofficer.objects.get(id=vid)
    
    officerdata.officer_status = 1
    officerdata.save()
    return redirect("Administrator:officerverification")
def officerreject(request,rid):
    officerdata=tbl_agricultureofficer.objects.get(id=rid)
    officerdata.officer_status = 2
    officerdata.save()
    return redirect("Administrator:officerverification")
def farmerverify(request,vid):
    farmdata=tbl_farmerreg.objects.get(id=vid)
    farmdata.farmer_status = 1
    farmdata.save()
    return redirect("Administrator:farmerlist")
def farmerreject(request,rid):
    farmdata=tbl_farmerreg.objects.get(id=rid)
    farmdata.farmer_status = 2
    farmdata.save()
    return redirect("Administrator:farmerlist")
def insuranceplan(request):
    insurancedata=tbl_insuranceplan.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_plname")
        detail=request.POST.get("txt_details")
        amount=request.POST.get("txt_amount")
        file=request.FILES.get("txt_file")
        tbl_insuranceplan.objects.create(insurance_name=name,insurance_details=detail,insurance_amount=amount, insurance_file=file)
        insurancedata=tbl_insuranceplan.objects.all()
        return render(request,'Administrator/InsurancePlan.html',{'msg':"Data Inserted",'insurancedata':insurancedata})
    else:
        return render(request,'Administrator/InsurancePlan.html',{'insurancedata':insurancedata})
def editplan(request,eid):
    editdata = tbl_insuranceplan.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get("txt_plname")
        detail=request.POST.get("txt_details")
        amount=request.POST.get("txt_amount")
        file=request.FILES.get("txt_file")
        editdata.insurance_name = name
        editdata.insurance_details = detail
        editdata.insurance_amount = amount
        if file:
            editdata.insurance_file = file
        editdata.save()
        insurancedata=tbl_insuranceplan.objects.all()
        return render(request,'Administrator/InsurancePlan.html',{'msg':"Data Edited",'insurancedata':insurancedata})
    else:
        return render(request,'Administrator/InsurancePlan.html',{"editdata":editdata})
def delplan(request,did):
    tbl_insuranceplan.objects.get(id=did).delete()
    return redirect("Administrator:insuranceplan")

def vehicletype(request):
    vehicledata=tbl_vehicletype.objects.all()
    if request.method == "POST":
        vehicle=request.POST.get("txt_vehicle")
        tbl_vehicletype.objects.create(vehicle_type=vehicle)
        vehicledata=tbl_vehicletype.objects.all()
        return render(request,'Administrator/VehicleType.html',{'msg':"Data Inserted",'vehicledata':vehicledata})
    else:
        return render(request,'Administrator/VehicleType.html')

def vehicledetail(request):
    vehicledata=tbl_vehicletype.objects.all()
    detaildata=tbl_vehicledetail.objects.all()
    if request.method == "POST":
        VehicleNo=request.POST.get("txt_vehicleno")
        feature=request.POST.get("txt_features")
        photo=request.FILES.get("txt_photo")
        rent=request.POST.get("txt_rent")
        vehicleid=tbl_vehicletype.objects.get(id=request.POST.get("txt_vehicle"))
        tbl_vehicledetail.objects.create(veh_no=VehicleNo,veh_features=feature,veh_photo=photo,veh_rent=rent,vehicletype=vehicleid)
        detaildata=tbl_vehicledetail.objects.all()
        return render(request,'Administrator/VehicleDetails.html',{'msg':"Data Inserted",'detaildata':detaildata,'vehicledata':vehicledata})
    else:
        return render(request,'Administrator/VehicleDetails.html',{'detaildata':detaildata,'vehicledata':vehicledata})

def deldetail(request,did):
    tbl_vehicledetail.objects.get(id=did).delete()
    return redirect("Administrator:vehicledetail")

def editdetail(request,eid):
    vehicledata=tbl_vehicletype.objects.all()
    editdata = tbl_vehicledetail.objects.get(id=eid)
    if request.method == "POST":
        vehicletype=tbl_vehicletype.objects.get(id=request.POST.get("txt_vehicle"))
        vehicleno=request.POST.get("txt_vehicleno")
        features=request.POST.get("txt_features")
        rent=request.POST.get("txt_rent")
        editdata.veh_no = vehicleno
        editdata.veh_features = features
        editdata.veh_rent = rent
        editdata.vehicletype=vehicletype
        editdata.save()
        return redirect('Administrator:vehicledetail')
    else:
        return render(request,'Administrator/VehicleDetails.html',{"editdata":editdata,"vehicledata":vehicledata})

def viewfeedback(request):
    feeddata=tbl_feedback.objects.all()
    return render(request,'Administrator/ViewFeedback.html',{'feeddata':feeddata})

def viewrequest(request):
    applydata=tbl_apply.objects.all()
    return render(request,'Administrator/ViewRequest.html',{'applydata':applydata})

def applyaccept(request,aid):
    applydata=tbl_apply.objects.get(id=aid)
    applydata.apply_status = 3
    applydata.save()
    return redirect("Administrator:viewrequest")

def applyreject(request,rid):
    applydata=tbl_apply.objects.get(id=rid)
    applydata.apply_status = 2
    applydata.save()
    return redirect("Administrator:viewrequest")

def viewbooking(request):
    cartdata=tbl_cart.objects.all()
    productdata=tbl_product.objects.all()
    bookdata=tbl_booking.objects.all()
    farmdata=tbl_farmerreg.objects.all()
    return render(request,'Administrator/ViewBooking.html',{'cartdata':cartdata,'productdata':productdata,'bookdata':bookdata,'farmdata':farmdata})

def viewvehiclebooking(request):
    bookdata=tbl_vehiclebooking.objects.all()
    return render(request,'Administrator/ViewVehicleBooking.html',{'bookdata':bookdata})

def vbook_accept(request, vid):
    bookdata = tbl_vehiclebooking.objects.get(id=vid)
    bookdata.vbook_status = 2
    bookdata.save()
    return redirect('Administrator:viewvehiclebooking')

def vbook_complete(request, vid):
    bookdata = tbl_vehiclebooking.objects.get(id=vid)
    bookdata.vbook_status = 3
    bookdata.save()
    return redirect('Administrator:viewvehiclebooking')

def viewclaim(request):
    claimdata=tbl_apply.objects.filter(claim_status__gte=1)
    return render(request,'Administrator/ViewClaims.html',{'claimdata':claimdata})

def addamount(request,aid):
    claimdata=tbl_apply.objects.get(id=aid)
    if request.method == "POST":
        amt = request.POST.get("txt_amount")
        claimdata.claim_amount = amt
        claimdata.claim_status = 3
        claimdata.save()
        return redirect("Administrator:viewclaim")
    return render(request,'Administrator/AddAmount.html')

def vehiclegallery(request,vid):
    vehicledata=tbl_vehicledetail.objects.get(id=vid)
    gallerydata=tbl_productgallery.objects.filter(vehicle_id=vehicledata)
    if request.method == "POST":
        file=request.FILES.get("txt_file")
        desc=request.POST.get("txt_desc")
        tbl_productgallery.objects.create(gallery_file=file,gallery_desc=desc,vehicle_id=vehicledata)
        return render(request,'Administrator/VehicleGallery.html',{'msg':"Data Inserted",'gallerydata':gallerydata,'vehicledata':vehicledata})
    else:
        return render(request,'Administrator/VehicleGallery.html',{'gallerydata':gallerydata})
    return render(request,'Administrator/VehicleGallery.html',{'gallerydata':gallerydata})

def logout(request):
    del request.session['aid']
    return redirect('Guest:Login')