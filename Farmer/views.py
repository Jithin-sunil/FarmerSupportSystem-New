from django.shortcuts import render,redirect
from Guest.models import *
from AgricultureOfficer.models import*
from Farmer.models import *
from Administrator.models import *
from django.db.models import Sum
from django.http import JsonResponse
import os
import numpy as np
from PIL import Image
from skimage.io import imread
from keras.models import load_model
from django.http import JsonResponse
from keras.preprocessing import image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import img_to_array
from tensorflow.keras.applications.resnet50 import preprocess_input, decode_predictions

# Create your views here.
def logout(request):
    del request.session['fid']
    return redirect("Guest:Login")

def editprofie(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")
        farmdata.farmer_name=name
        farmdata.farmer_email=email
        farmdata.farmer_contact=contact
        farmdata.farmer_address=address
        farmdata.save()
        return render(request,'Farmer/EditProfile.html',{'farmdata':farmdata})
    else:
        return render(request,'Farmer/EditProfile.html',{'farmdata':farmdata})
def myprofile(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    return render(request,'Farmer/MyProfile.html',{'farmdata':farmdata})

def changepassword(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    currentpassword=farmdata.farmer_password
    if request.method == "POST":
        oldpaasword=request.POST.get("txt_oldpassword")
        newpassword=request.POST.get("txt_newpassword")
        retypepassword=request.POST.get("txt_retypepassword")
        if oldpaasword == farmdata.farmer_password:
            if newpassword == retypepassword:
                farmdata.farmer_password=newpassword
                farmdata.save()
                return render(request,'Farmer/ChangePassword.html',{'msg':"Password Updated.."})
            else:
                return render(request,'Farmer/ChangePassword.html',{'msg':"Password does not match"})
        else:
            return render(request,'Farmer/ChangePassword.html',{'msg':"Incorrect Password",})
    else:
            return render(request,'Farmer/ChangePassword.html')
            
def homepage(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    return render(request,'Farmer/HomePage.html',{'farmdata':farmdata})

def viewplan(request):
    insurancedata=tbl_insuranceplan.objects.all()
    return render(request,'Farmer/ViewPlan.html',{'insurancedata':insurancedata})

def viewvehicle(request):
    vehicles = tbl_vehicledetail.objects.all()
    ar = [1, 2, 3, 4, 5]
    parry = []
    for i in vehicles:
        ratecount = tbl_rating.objects.filter(vehicle_id=i.id).count()
        tot = 0
        if ratecount > 0:
            ratedata = tbl_rating.objects.filter(vehicle_id=i.id)
            for j in ratedata:
                tot += j.rating
            avg = tot // ratecount
            parry.append(avg)
        else:
            parry.append(0)
    datas = zip(vehicles, parry)
    return render(request, 'Farmer/ViewVehicle.html', {'detaildata': datas, 'ar': ar})

def viewnotification(request):
    notidata=tbl_notification.objects.all()
    return render(request,'Farmer/ViewNotification.html',{'notidata':notidata})

def feedback(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    feeddata=tbl_feedback.objects.filter(farmer_id=farmdata)
    if request.method == "POST":
        content=request.POST.get("txt_content")
        tbl_feedback.objects.create(feedback_content=content,farmer_id=farmdata)
        return render(request,'Farmer/Feedback.html',{'msg':"Data inserted",'feeddata':feeddata})
    else:
        return render(request,'Farmer/Feedback.html',{'feeddata':feeddata})
    return render(request,'Farmer/Feedback.html')

def delfeed(request,did):
    tbl_feedback.objects.get(id=did).delete()
    return redirect("Farmer:feedback")

def apply(request, pid):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    officerdata=tbl_agricultureofficer.objects.filter(officer_place=farmdata.farmer_place).first()
    if not officerdata:
        officerdata=tbl_agricultureofficer.objects.first()
    plandata=tbl_insuranceplan.objects.get(id=pid)
    if request.method == "POST":
        a=request.FILES.get("txt_file")
        b=request.POST.get("txt_details")
        c=request.POST.get("txt_amount")
        tbl_apply.objects.create(apply_file=a,apply_details=b,apply_amount=c,farmer_id=farmdata,officer_id=officerdata,plan_id=plandata)
        return redirect('Farmer:myapply')
    else:
        return render(request,'Farmer/Apply.html',{'mode':'apply'})

def myapply(request):
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    applydata=tbl_apply.objects.filter(farmer_id=farmdata)
    return render(request,'Farmer/MyApply.html',{'applydata':applydata})

def viewproduct(request):
    products = tbl_product.objects.all()
    ar = [1, 2, 3, 4, 5]
    parry = []
    for i in products:
        ratecount = tbl_rating.objects.filter(product_id=i.id).count()
        tot = 0
        if ratecount > 0:
            ratedata = tbl_rating.objects.filter(product_id=i.id)
            for j in ratedata:
                tot += j.rating
            avg = tot // ratecount
            parry.append(avg)
        else:
            parry.append(0)
    datas = zip(products, parry)
    return render(request, 'Farmer/ViewProduct.html', {'productdata': datas, 'ar': ar})

def addtocart(request,cid):
    product=tbl_product.objects.get(id=cid)
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    
    def render_view_product(msg):
        products = tbl_product.objects.all()
        ar = [1, 2, 3, 4, 5]
        parry = []
        for i in products:
            ratecount = tbl_rating.objects.filter(product_id=i.id).count()
            tot = 0
            if ratecount > 0:
                ratedata = tbl_rating.objects.filter(product_id=i.id)
                for j in ratedata:
                    tot += j.rating
                avg = tot // ratecount
                parry.append(avg)
            else:
                parry.append(0)
        datas = zip(products, parry)
        return render(request, 'Farmer/ViewProduct.html', {'productdata': datas, 'ar': ar, 'msg': msg})

    books2 = tbl_booking.objects.filter(farmer_id=farmdata, booking_status=5) # Delivered
    for b in books2:
        cart2 = tbl_cart.objects.filter(booking_id=b, product_id=product).count()
        if cart2 > 0:
            return render_view_product("Already Purchased")

    book_count = tbl_booking.objects.filter(farmer_id=farmdata, booking_status=0).count()
    if book_count > 0:
        booking = tbl_booking.objects.get(farmer_id=farmdata, booking_status=0)
        cart_count = tbl_cart.objects.filter(booking_id=booking, product_id=product).count()
        if cart_count > 0:
            return render_view_product("Already Added")
        else:
            tbl_cart.objects.create(booking_id=booking, product_id=product, cart_quantity=1)
            return render_view_product("Added to Cart")
    else:
        booking = tbl_booking.objects.create(farmer_id=farmdata)
        tbl_cart.objects.create(booking_id=booking, product_id=product, cart_quantity=1)
        return render_view_product("Added to Cart")

def mycart(request):
    if request.method=="POST":
        bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
        bookingdata.booking_amount=request.POST.get("carttotalamt")
        bookingdata.booking_status=1
        bookingdata.save()
        cart = tbl_cart.objects.filter(booking_id=bookingdata)
        for i in cart:
            i.cart_status = 1
            i.save()
        return redirect("Farmer:payment")
    else:
        bookcount = tbl_booking.objects.filter(farmer_id=request.session["fid"],booking_status=0).count()
        if bookcount > 0:
            book = tbl_booking.objects.get(farmer_id=request.session["fid"],booking_status=0)
            request.session["bookingid"] = book.id
            cart = tbl_cart.objects.filter(booking_id=book)
            for i in cart:
                total_stock = tbl_stock.objects.filter(product_id=i.product_id.id).aggregate(total=Sum('stock_quantity'))['total']
                total_cart = tbl_cart.objects.filter(product_id=i.product_id.id, cart_status=1).aggregate(total=Sum('cart_quantity'))['total']
                if total_stock is None:
                    total_stock = 0
                if total_cart is None:
                    total_cart = 0
                total =  total_stock - total_cart
                i.total_stock = total
            return render(request,"Farmer/MyCart.html",{'cartdata':cart})
        else:
            return render(request,"Farmer/MyCart.html")

def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("Farmer:mycart")

def CartQty(request):
   qty=request.GET.get('QTY')
   cartid=request.GET.get('ALT')
   cartdata=tbl_cart.objects.get(id=cartid)
   cartdata.cart_quantity=qty
   cartdata.save()
   return redirect("Farmer:mycart")    

def mybooking(request):
    farmdata = tbl_farmerreg.objects.get(id=request.session['fid'])
    bookingdata = tbl_booking.objects.filter(farmer_id=farmdata, booking_status__gte=1).order_by('-booking_date')
    return render(request,'Farmer/MyBooking.html',{'bookingdata':bookingdata})

def claim(request,aid):
    applydata=tbl_apply.objects.get(id=aid)
    if request.method == "POST":
        a=request.FILES.get("txt_file")
        b=request.POST.get("txt_details")
        c=request.POST.get("txt_amount")
        applydata.claim_details=b
        applydata.claim_file=a
        applydata.claim_amount=c
        applydata.claim_status=1 # Claim Pending
        applydata.save()
        return redirect('Farmer:myapply')
    else:
        return render(request,'Farmer/Apply.html',{'mode':'claim'})

def payment(request):
    bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
    if request.method == "POST" :
        bookingdata.booking_status = 2
        bookingdata.save()
        return redirect('Farmer:mybooking')
    else:
        return render(request,'Farmer/Payment.html',{'bookingdata':bookingdata})

def rating(request, product_id=None):
    parray = [1, 2, 3, 4, 5]
    mid = product_id
    counts = tbl_rating.objects.filter(product_id=mid).count()
    stardata = tbl_rating.objects.filter(product_id=mid).order_by('-date')
    type = "product"
    
    if counts > 0:
        res = sum(i.rating for i in stardata)
        avg = res // counts
        return render(request, "Farmer/Rating.html", {'mid': mid, 'data': stardata, 'ar': parray, 'avg': avg, 'count': counts, 'type': type})
    else:
        return render(request, "Farmer/Rating.html", {'mid': mid, 'type': type})

def vehiclerating(request, vehicle_id=None):
    parray = [1, 2, 3, 4, 5]
    mid = vehicle_id
    counts = tbl_rating.objects.filter(vehicle_id=mid).count()
    stardata = tbl_rating.objects.filter(vehicle_id=mid).order_by('-date')
    type = "vehicle"
    
    if counts > 0:
        res = sum(i.rating for i in stardata)
        avg = res // counts
        return render(request, "Farmer/Rating.html", {'mid': mid, 'data': stardata, 'ar': parray, 'avg': avg, 'count': counts, 'type': type})
    else:
        return render(request, "Farmer/Rating.html", {'mid': mid, 'type': type})

def ajaxstar(request):
    parray = [1, 2, 3, 4, 5]
    rating_data = request.GET.get('rating_data')
    farmer_review = request.GET.get('user_review')
    pid = request.GET.get('pid')
    type = request.GET.get('type')
    farmdata = tbl_farmerreg.objects.get(id=request.session['fid'])
    
    if type == "product":
        productdata = tbl_product.objects.get(id=pid)
        tbl_rating.objects.create(farmer_id=farmdata, content=farmer_review, rating=rating_data, product_id=productdata)
        stardata = tbl_rating.objects.filter(product_id=pid).order_by('-date')
    else:
        vehicledata = tbl_vehicledetail.objects.get(id=pid)
        tbl_rating.objects.create(farmer_id=farmdata, content=farmer_review, rating=rating_data, vehicle_id=vehicledata)
        stardata = tbl_rating.objects.filter(vehicle_id=pid).order_by('-date')
        
    return render(request, "Farmer/AjaxRating.html", {'data': stardata, 'ar': parray})

def starrating(request):
    five = four = three = two = one = 0
    type = request.GET.get("type")
    pid = request.GET.get("pdt")
    if type == "product":
        rate = tbl_rating.objects.filter(product_id=pid)
        ratecount = tbl_rating.objects.filter(product_id=pid).count()
    else:
        rate = tbl_rating.objects.filter(vehicle_id=pid)
        ratecount = tbl_rating.objects.filter(vehicle_id=pid).count()

    for i in rate:
        if int(i.rating) == 5:
            five = five + 1
        elif int(i.rating) == 4:
            four = four + 1
        elif int(i.rating) == 3:
            three = three + 1
        elif int(i.rating) == 2:
            two = two + 1
        elif int(i.rating) == 1:
            one = one + 1
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)

def viewmore(request,vid):
    productdata=tbl_product.objects.get(id=vid)
    gallerydata=tbl_productgallery.objects.filter(product_id=vid)
    ratedata=tbl_rating.objects.filter(product_id=vid)
    return render(request,'Farmer/ViewMore.html',{'productdata':productdata,'gallerydata':gallerydata,'ratedata':ratedata})

def vehiclebooking(request,vid):
    vehicledata=tbl_vehicledetail.objects.get(id=vid)
    farmdata=tbl_farmerreg.objects.get(id=request.session['fid'])
    count = tbl_vehiclebooking.objects.filter(vehicle_id=vehicledata, farmer_id=farmdata).count()
    if count > 0:
        detaildata=tbl_vehicledetail.objects.all()
        return render(request, 'Farmer/ViewVehicle.html', {'msg': "Already Booked", 'detaildata': detaildata})
    tbl_vehiclebooking.objects.create(farmer_id=farmdata,vehicle_id=vehicledata,vbook_amount=vehicledata.veh_rent)
    return redirect('Farmer:myvehiclebooking')

def vehiclepayment(request,vid):
    vehiclebookdata = tbl_vehiclebooking.objects.get(id=vid)
    if request.method == "POST":
        vehiclebookdata.vbook_status = 1
        vehiclebookdata.save()
        return redirect('Farmer:myvehiclebooking')
    else:
        return render(request,'Farmer/VehiclePayment.html',{'vehiclebookdata':vehiclebookdata})
    
def myvehiclebooking(request):
    farmdata = tbl_farmerreg.objects.get(id=request.session['fid'])
    bookdata=tbl_vehiclebooking.objects.filter(farmer_id=farmdata)
    return render(request,'Farmer/MyVehicleBooking.html',{'bookdata':bookdata})

# Create your views here.
# Load the model once when the server starts
# Load the model
MODEL_PATH = os.path.join("Assets","Model", "updated.h5")
model = load_model(MODEL_PATH)

# Define class labels
class_names = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy', 
    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy', 
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 'Corn_(maize)___Common_rust_', 
    'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 'Grape___Black_rot', 
    'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy', 
    'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy', 
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 
    'Potato___Late_blight', 'Potato___healthy', 'Raspberry___healthy', 'Soybean___healthy', 
    'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy', 
    'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
    'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
    'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 
    'Tomato___healthy'
]

def predict_image(request):
    predicted_class = "No prediction made"

    if request.method == "POST" and request.FILES.get("image"):
        uploaded_image = request.FILES["image"]
        try:
            # Read and preprocess the image
            from PIL import Image
            img = Image.open(uploaded_image)
            img = img.resize((224, 224))  # Resize image to match model input
            img_array = img_to_array(img)  # Convert to array
            img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
            img_array = img_array / 255.0
            # Make prediction
            predictions = model.predict(img_array)
            pred_index = np.argmax(predictions)
            confidence = float(np.max(predictions))  # Confidence score
            predicted_class = class_names[pred_index]
            print(predictions)
            # Render the result
            return render(
                request, 
                "Farmer/Predict.html", 
                {"prediction": predicted_class, "confidence": f"{confidence:.2%}"}
            )
        except Exception as e:
            return render(
                request, 
                "Farmer/Predict.html", 
                {"error": f"An error occurred: {str(e)}"}
            )
    else:
        return render(request, "Farmer/Predict.html")