from rest_framework.viewsets import ModelViewSet
from rest_framework import generics
from .models import *
from .serializers import *

class bookview(ModelViewSet):

    queryset = Book.objects.all()

    serializer_class = book_serializer


class laptopview(generics.ListCreateAPIView):

    def get_queryset(self):
        return Laptops.objects.filter(brand='dell')#to get the desired data but it always show the filter data
    
    def perform_create(self, serializer):
        
        serializer.save(user_type="high performance")#when we create an object the user_type will be same

    queryset=Laptops.objects.all()
    serializer_class=Laptop_serializer

class laptopgetview(generics.RetrieveUpdateDestroyAPIView):

    def perform_update(self, serializer):
        
        serializer.save(user_type="low performance")#same as the post but here the value will be overrided


    queryset=Laptops.objects.all()
    serializer_class=Laptop_serializer