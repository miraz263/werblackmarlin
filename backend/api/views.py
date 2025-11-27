from rest_framework import generics
from .models import Service, BlogPost, ContactMessage
from .serializers import ServiceSerializer, BlogPostSerializer, ContactMessageSerializer


class ServiceListCreate(generics.ListCreateAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer


class ServiceDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    lookup_field = 'slug'


class BlogList(generics.ListAPIView):
    queryset = BlogPost.objects.filter(published=True).order_by('-published_at')
    serializer_class = BlogPostSerializer


class ContactCreate(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
