from django.shortcuts import render,redirect
from Guest.models import *
from AgricultureOfficer.models import *
from Administrator.models import *
from Farmer.models import *


# Create your views here.
def logout(request):
    del request.session['oid']
    return redirect('Guest:Login')
def editprofie(request):
    officerdata=tbl_agricultureofficer.objects.get(id=request.session['oid'])
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        officerdata.officer_name=name
        officerdata.officer_email=email
        officerdata.officer_contact=contact
        officerdata.officer_address=address
        officerdata.save()
        return render(request,'AgricultureOfficer/EditProfile.html',{'officerdata':officerdata})
    else:
        return render(request,'AgricultureOfficer/EditProfile.html',{'officerdata':officerdata})
def myprofile(request):
    officerdata=tbl_agricultureofficer.objects.get(id=request.session['oid'])
    return render(request,'AgricultureOfficer/MyProfile.html',{'officerdata':officerdata})

def changepassword(request):
    officerdata=tbl_agricultureofficer.objects.get(id=request.session['oid'])
    currentpassword=officerdata.officer_password
    if request.method == "POST":
        oldpaasword=request.POST.get("txt_oldpassword")
        newpassword=request.POST.get("txt_newpassword")
        retypepassword=request.POST.get("txt_retypepassword")
        if oldpaasword == officerdata.officer_password:
            if newpassword == retypepassword:
                officerdata.officer_password=newpassword
                officerdata.save()
                return render(request,'AgricultureOfficer/ChangePassword.html',{'msg':"Password Updated.."})
            else:
                return render(request,'AgricultureOfficer/ChangePassword.html',{'msg':"Password does not match"})
        else:
            return render(request,'AgricultureOfficer/ChangePassword.html',{'msg':"Incorrect Password",})
    else:
            return render(request,'AgricultureOfficer/ChangePassword.html')
            
def homepage(request):
    officerdata=tbl_agricultureofficer.objects.get(id=request.session['oid'])
    return render(request,'AgricultureOfficer/HomePage.html',{'officerdata':officerdata})

def notification(request):
    notidata=tbl_notification.objects.all()
    if request.method == "POST":
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        tbl_notification.objects.create(noti_title=title,noti_content=content)
        return render(request,'AgricultureOfficer/Notification.html',{'msg':"Data Inserted",'notidata':notidata})
    else:
        return render(request,'AgricultureOfficer/Notification.html',{'notidata':notidata})

def delnotification(request,did):
    tbl_notification.objects.get(id=did).delete()
    return redirect("AgricultureOfficer:notification")

def viewrequest(request):
    officer = tbl_agricultureofficer.objects.get(id=request.session['oid'])
    applydata=tbl_apply.objects.filter(apply_status=3, officer_id=officer)
    return render(request,'AgricultureOfficer/ViewRequest.html',{'applydata':applydata})

def applyaccept(request,aid):
    applydata=tbl_apply.objects.get(id=aid)
    applydata.apply_status = 1
    applydata.save()
    return redirect("AgricultureOfficer:viewrequest")

def applyreject(request,rid):
    applydata=tbl_apply.objects.get(id=rid)
    applydata.apply_status = 2
    applydata.save()
    return redirect("AgricultureOfficer:viewrequest")

def product(request):
    categorydata=tbl_category.objects.all()
    subcategorydata=tbl_subcategory.objects.all()
    productdata=tbl_product.objects.all()
    if request.method == "POST":
        name=request.POST.get("txt_name")
        description=request.POST.get("txt_description")
        price=request.POST.get("txt_price")
        photo=request.FILES.get("txt_photo")
        subcategory=tbl_subcategory.objects.get(id=request.POST.get("txt_subcategory"))
        tbl_product.objects.create(product_name=name,product_description=description,product_price=price,product_photo=photo,product_subcategory=subcategory)
        productdata=tbl_product.objects.all()
        return render(request,'AgricultureOfficer/Product.html',{'msg':"Data Inserted","productdata":productdata,"categorydata":categorydata,"subcategorydata":subcategorydata})
    else:
        return render(request,'AgricultureOfficer/Product.html',{"categorydata":categorydata,"productdata":productdata,"subcategorydata":subcategorydata})

def stock(request,pid):
    stockdata=tbl_stock.objects.all()
    productdata=tbl_product.objects.get(id=pid)
    if request.method == "POST":
        qty=request.POST.get("txt_stock")
        tbl_stock.objects.create(stock_quantity=qty,product_id=productdata)
        stockdata=tbl_stock.objects.filter(product_id=productdata)
        return render(request,'AgricultureOfficer/Stock.html',{'msg':"Data Inserted",'stockdata':stockdata,'productdata':productdata})
    else:
        stockdata=tbl_stock.objects.filter(product_id=productdata)
        return render(request,'AgricultureOfficer/Stock.html',{'stockdata':stockdata,'productdata':productdata})
    return render(request,'AgricultureOfficer/Stock.html')

def delstock(request,did):
    stock = tbl_stock.objects.get(id=did)
    pid = stock.product_id.id
    stock.delete()
    return redirect('AgricultureOfficer:stock', pid=pid)

def productgallery(request,pid):
    gallerydata=tbl_productgallery.objects.all()
    productdata=tbl_product.objects.get(id=pid)
    if request.method == "POST":
        file=request.FILES.get("txt_file")
        description=request.POST.get("txt_desc")
        tbl_productgallery.objects.create(gallery_file=file,gallery_desc=description,product_id=productdata)
        gallerydata=tbl_productgallery.objects.filter(product_id=productdata)
        return render(request,'AgricultureOfficer/ProductGallery.html',{'msg':"Data Inserted",'gallerydata':gallerydata,'productdata':productdata})
    else:
        gallerydata=tbl_productgallery.objects.filter(product_id=productdata)
        return render(request,'AgricultureOfficer/ProductGallery.html',{'gallerydata':gallerydata,'productdata':productdata})
    return render(request,'AgricultureOfficer/ProductGallery.html')

def delgallery(request,did):
    gallery = tbl_productgallery.objects.get(id=did)
    pid = gallery.product_id.id
    gallery.delete()
    return redirect('AgricultureOfficer:productgallery', pid=pid)

def viewbooking(request):
    cartdata=tbl_cart.objects.all()
    productdata=tbl_product.objects.all()
    bookdata=tbl_booking.objects.all()
    farmdata=tbl_farmerreg.objects.all()
    return render(request,'AgricultureOfficer/ViewBooking.html',{'cartdata':cartdata,'productdata':productdata,'bookdata':bookdata,'farmdata':farmdata})

def packed(request,pid):
    bookdata=tbl_booking.objects.get(id=pid)
    bookdata.booking_status = 2
    bookdata.save()
    return redirect("AgricultureOfficer:viewbooking")
def shipped(request,sid):
    bookdata=tbl_booking.objects.get(id=sid)
    bookdata.booking_status = 3
    bookdata.save()
    return redirect("AgricultureOfficer:viewbooking")

def delivery(request,lid):
    bookdata=tbl_booking.objects.get(id=lid)
    bookdata.booking_status = 4
    bookdata.save()
    return redirect("AgricultureOfficer:viewbooking")
def delivered(request,yid):
    bookdata=tbl_booking.objects.get(id=yid)
    bookdata.booking_status = 5
    bookdata.save()
    return redirect("AgricultureOfficer:viewbooking")

def viewclaim(request):
    officer = tbl_agricultureofficer.objects.get(id=request.session['oid'])
    claimdata=tbl_apply.objects.filter(claim_status=1, officer_id=officer)
    return render(request,'AgricultureOfficer/ViewClaim.html',{'claimdata':claimdata})

def claimaccept(request, aid):
    claimdata=tbl_apply.objects.get(id=aid)
    claimdata.claim_status = 2
    claimdata.save()
    return redirect("AgricultureOfficer:viewclaim")

def claimreject(request, rid):
    claimdata=tbl_apply.objects.get(id=rid)
    claimdata.claim_status = 4 # Let's say 4 is rejected
    claimdata.save()
    return redirect("AgricultureOfficer:viewclaim")

def nearbyfarmers(request):
    officer = tbl_agricultureofficer.objects.get(id=request.session['oid'])
    farmers = tbl_farmerreg.objects.filter(farmer_place=officer.officer_place, farmer_status=1)
    return render(request, 'AgricultureOfficer/NearbyFarmers.html', {'farmers': farmers})

def viewvehiclebooking(request):
    bookdata = tbl_vehiclebooking.objects.all()
    return render(request, 'AgricultureOfficer/ViewVehicleBooking.html', {'bookdata': bookdata})

def vbook_accept(request, vid):
    bookdata = tbl_vehiclebooking.objects.get(id=vid)
    bookdata.vbook_status = 2
    bookdata.save()
    return redirect('AgricultureOfficer:viewvehiclebooking')

def vbook_complete(request, vid):
    bookdata = tbl_vehiclebooking.objects.get(id=vid)
    bookdata.vbook_status = 3
    bookdata.save()
    return redirect('AgricultureOfficer:viewvehiclebooking')