from rest_framework.serializers import ModelSerializer
from .models import *

class book_serializer(ModelSerializer):

    class Meta:

        model=Book
        fields='__all__'

class Laptop_serializer(ModelSerializer):

    class Meta:

        model=Laptops
        fields='__all__'


