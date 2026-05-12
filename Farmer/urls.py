from Farmer import views
from django.urls import path,include
app_name="Farmer"

urlpatterns = [
path('editprofile/',views.editprofie,name="editprofile"),
path('myprofile/',views.myprofile,name="myprofile"),
path('changepassword/',views.changepassword,name="changepassword"),
path('homepage/',views.homepage,name="homepage"),
path('viewplan/',views.viewplan,name="viewplan"),
path('viewvehicle/',views.viewvehicle,name="viewvehicle"),
path('viewnotification/',views.viewnotification,name="viewnotification"),
path('feedback/',views.feedback,name="feedback"),
path('delfeed/<int:did>',views.delfeed,name="delfeed"),
path('apply/<int:pid>',views.apply,name="apply"),
path('myapply/',views.myapply,name="myapply"),
path('viewproduct/',views.viewproduct,name="viewproduct"),
path('addtocart/<int:cid>',views.addtocart,name="addtocart"),
path('mycart/',views.mycart,name="mycart"),
path('mybooking/',views.mybooking,name="mybooking"),
path('DelCart/<int:did>',views.DelCart,name="DelCart"),
path('CartQty/',views.CartQty,name="CartQty"),
path('claim/<int:aid>',views.claim,name="claim"),
path('payment/',views.payment,name="payment"),
path('rating/<int:product_id>',views.rating,name="rating"),
path('vehiclerating/<int:vehicle_id>',views.vehiclerating,name="vehiclerating"),
path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
path('starrating/',views.starrating,name="starrating"),
path('viewmore/<int:vid>',views.viewmore,name="viewmore"),
path('vehiclebooking/<int:vid>',views.vehiclebooking,name="vehiclebooking"),
path('myvehiclebooking/',views.myvehiclebooking,name="myvehiclebooking"),
path('logout/',views.logout,name="logout"),
path('predict_image/',views.predict_image,name="predict_image"),
path('vehiclepayment/<int:vid>',views.vehiclepayment,name="vehiclepayment")
]