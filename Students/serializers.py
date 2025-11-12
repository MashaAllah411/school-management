from rest_framework.serializers import ModelSerializer
from .models import *

class student_serializer(ModelSerializer):

    class Meta:

        model=Student
        fields='__all__'

class task_serializer(ModelSerializer):

    class Meta:

        model=Task
        fields='__all__'

class student_data_serializer(ModelSerializer):

    all_task=task_serializer(many=True)

    class Meta:

        model=Student
        fields='__all__'

class task_data_serializer(ModelSerializer):#this serializer is used to show the data of forign key

    student_ref=student_serializer()
    class Meta:

        model=Task
        fields='__all__'

class Ranksheet_Serializer(ModelSerializer):

    class Meta:

        model = RankSheet
        fields = '__all__'