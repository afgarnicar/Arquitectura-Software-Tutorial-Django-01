from django.urls import path
from .views import CartRemoveAllView, CartView, ImageViewFactory, ProductIndexView, ProductShowView, homePageView, AboutPageView, ProductCreateView, ContactPageView, ImageViewNoDI
from .utils import ImageLocalStorage
from django.views.generic import TemplateView

urlpatterns = [
    path("", homePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('products/', ProductIndexView.as_view(), name='index'),
    path('products/create', ProductCreateView.as_view(), name='form'),
    path('products/<str:id>', ProductShowView.as_view(), name='show'),
    path('contact/', ContactPageView.as_view(), name='contact'),
    path("products/created",TemplateView.as_view(template_name="pages/products/success.html"),
name="product-created",
),
path('cart/', CartView.as_view(), name='cart_index'),  
path('cart/add/<str:product_id>', CartView.as_view(), name='cart_add'),
path('cart/removeAll', CartRemoveAllView.as_view(), name='cart_removeAll'),
path('image/', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_index'),
path('image/save', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_save'),
path('imagenotdi/', ImageViewNoDI.as_view(), name='imagenodi_index'),
path('image/save', ImageViewNoDI.as_view(), name='imagenodi_save'),
]