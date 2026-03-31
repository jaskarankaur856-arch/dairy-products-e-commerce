from django.contrib import admin
from django.urls import path
from app import views

# ✅ MEDIA IMPORT
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('login/', views.login_view, name='login'),
    path('registration/', views.registration, name='registration'),

    path('products/', views.products, name='products'),

    # ✅ ADD TO CART
    path('add/<int:id>/', views.add_to_cart, name='add_to_cart'),

    # ✅ CART PAGE
    path('cart/', views.cart, name='cart'),

    # ✅ CHECKOUT
    path('checkout/', views.checkout, name='checkout'),

    # ✅ REMOVE ITEM
    path('remove/<int:id>/', views.remove_item, name='remove_item'),

    # OTHER PAGES
    path('about_us/', views.about, name='about_us'),
    path('contact_us/', views.contact, name='contact_us'),

    path('order_success/', views.order_success, name='order_success'),
]

# ✅ VERY IMPORTANT (IMAGE SHOW FIX)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
    from django.contrib.auth import views as auth_views

