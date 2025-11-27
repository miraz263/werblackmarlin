from django.urls import path
from . import views


urlpatterns = [
path('services/', views.ServiceListCreate.as_view(), name='services-list'),
path('services/<slug:slug>/', views.ServiceDetail.as_view(), name='service-detail'),
path('blog/', views.BlogList.as_view(), name='blog-list'),
path('contact/', views.ContactCreate.as_view(), name='contact-create'),
]