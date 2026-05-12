from AgricultureOfficer import views
from django.urls import path,include
app_name="AgricultureOfficer"

urlpatterns = [
path('editprofile/',views.editprofie,name="editprofile"),
path('myprofile/',views.myprofile,name="myprofile"),
path('changepassword/',views.changepassword,name="changepassword"),
path('homepage/',views.homepage,name="homepage"),
path('notification/',views.notification,name="notification"),
path('delnotification/<int:did>',views.delnotification,name="delnotification"),
path('viewrequest/',views.viewrequest,name="viewrequest"),
path("applyaccept/<int:aid>",views.applyaccept,name="applyaccept"),
path("applyreject/<int:rid>",views.applyreject,name="applyreject"),
path("product/",views.product,name="product"),
path("stock/<int:pid>",views.stock,name="stock"),
path("delstock/<int:did>",views.delstock,name="delstock"),
path("productgallery/<int:pid>",views.productgallery,name="productgallery"),
path("delgallery/<int:did>",views.delgallery,name="delgallery"),
path('viewbooking/',views.viewbooking,name="viewbooking"),
path('packed/<int:pid>',views.packed,name="packed"),
path('shipped/<int:sid>',views.shipped,name="shipped"),
path('delivery/<int:lid>',views.delivery,name="delivery"),
path('delivered/<int:yid>',views.delivered,name="delivered"),
path('viewclaim/',views.viewclaim,name="viewclaim"),
path('claimaccept/<int:aid>',views.claimaccept,name="claimaccept"),
path('claimreject/<int:rid>',views.claimreject,name="claimreject"),
path('nearbyfarmers/',views.nearbyfarmers,name="nearbyfarmers"),
path('viewvehiclebooking/',views.viewvehiclebooking,name="viewvehiclebooking"),
path('vbook_accept/<int:vid>',views.vbook_accept,name="vbook_accept"),
path('vbook_complete/<int:vid>',views.vbook_complete,name="vbook_complete"),
path('logout/',views.logout,name="logout")
]