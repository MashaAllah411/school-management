from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated

class StudentAPI(APIView):

    #permission_classes=[IsAuthenticated]

    def get(self,request):

        all_student=Student.objects.all()

        get_student=student_data_serializer(all_student,many=True).data
        """student_list=[]

        for i in all_student:

            student_dict={
                "id":i.id,
                "name":i.name,
                "age":i.age
            }

            student_list.append(student_dict)"""

        return Response(get_student)

    def post(self,request):
        print(request.data)

        new_student=Student(name=request.data['name'],age=request.data['age'])
        new_student.save()


        return Response("New student created")

    def patch(self,request,student_id):

        student_data=Student.objects.filter(id=student_id)

        student_data.update(name=request.data['name'],age=request.data['age'])

        return Response("Student data updated")
    
    def delete(self,request,student_id):

        student_data=Student.objects.get(id=student_id)

        student_data.delete()

        return Response("student data has deleted")

class taskserializer(APIView):

    #permission_classes=[IsAuthenticated]

    def get(self,request,task_id=None):
        
        if task_id == None:

            all_task=Task.objects.all()

            task_get=task_data_serializer(all_task,many=True).data

            return Response(task_get)
        else:

            task=Task.objects.get(id=task_id)

            gettask=task_data_serializer(task).data

            return Response(gettask)

    def post(self,request):

        new_task=task_serializer(data=request.data)

        if new_task.is_valid():
            new_task.save()
            return Response("new task added")

        else:
            return Response(new_task.errors)
        
    def patch(self,request,task_id):

        task=Task.objects.get(id=task_id)

        update_task=task_serializer(task,data=request.data,partial=True)#by using the partial we can able to update specific data it allows us to do instead of udate all value

        if update_task.is_valid():
            update_task.save()
            return Response("new task updated")

        else:
            return Response(update_task.errors)
        

    def delete(self,request,task_id):

        task=Task.objects.get(id=task_id)

        task.delete()

        return Response("task deleted")
    

        
"""class taskbyid(APIView):
    def get(self,request,task_id):
        
        task=Task.objects.get(id=task_id)

        gettask=task_serializer(task).data

        return Response(gettask)
    
    def patch(self,request,task_id):

        task=Task.objects.get(id=task_id)

        update_task=task_serializer(task,data=request.data,partial=True)#by using the partial we can able to update specific data it allows us to do instead of udate all value

        if update_task.is_valid():
            update_task.save()
            return Response("new task updated")

        else:
            return Response(update_task.errors)
        

    def delete(self,request,task_id):

        task=Task.objects.get(id=task_id)

        task.delete()

        return Response("task deleted")"""

class RankSheetView(APIView):

    def get(self,request,id=None):

        if id==None:

            all_rank=RankSheet.objects.all()

            get_marks=Ranksheet_Serializer(all_rank,many=True).data

            return Response(get_marks)
        
        else:

            rank=RankSheet.objects.get(id=id)

            get_mark=Ranksheet_Serializer(rank).data

            return Response(get_mark)




    def post(self,request):

        total_marks=request.data['tamil']+request.data['english']+request.data['maths']+request.data['science']+request.data['social']
        average_marks=total_marks/5

        if (request.data['tamil'] >=35) and (request.data['english']>=35) and (request.data['maths']>=35) and  (request.data['science']>=35) and (request.data['social']>=35) :
            
            student_result=True

        else:

            student_result=False



        marks=RankSheet(tamil=request.data['tamil'],english=request.data['english'],maths=request.data['maths'],
                        science=request.data['science'],social=request.data['social'],total=total_marks,average=average_marks,result=student_result)
        
        marks.save()

        return Response("saved")
    
    def patch(self,request,id=None):

        update_marks=RankSheet.objects.filter(id=id)

        total_marks=request.data['tamil']+request.data['english']+request.data['maths']+request.data['science']+request.data['social']
        average_marks=total_marks/5

        if (request.data['tamil'] >=35) and (request.data['english']>=35) and (request.data['maths']>=35) and  (request.data['science']>=35) and (request.data['social']>=35) :
            
            student_result=True

        else:

            student_result=False

        update_marks.update(tamil=request.data['tamil'],english=request.data['english'],maths=request.data['maths'],
                        science=request.data['science'],social=request.data['social'],total=total_marks,average=average_marks,result=student_result)

        
        

    def delete(self,request,id):

        get_data=RankSheet.objects.get(id=id)

        get_data.delete()

        return Response("data gets deleted")

@api_view(['GET','POST'])
def task_get_post(request):

    if request.method=="GET":

        task=Task.objects.all()

        all_task=task_serializer(task,many=True).data

        return Response(all_task)
    
    elif request.method=="POST":

        post_data=task_serializer(data=request.data)

        if post_data.is_valid():
            post_data.save()
            return Response("data is saved")
        
        else:
            return Response(post_data.errors)
        


@api_view(["GET","PUT","PATCH","DELETE"])
def get_update_delete(request,id):

    task=Task.objects.get(id=id)

    if request.method=="GET":

        task_by_id=task_serializer(task).data

        return Response(task_by_id)
    
    elif request.method=="PUT":

        task_put=task_serializer(task,data=request.data,partial=True)

        if task_put.is_valid():
            task_put.save()
            return Response("updated")
        else:
            return Response(task_put.errors)
        
    elif request.method=="PATCH":

        task_put=task_serializer(task,data=request.data,partial=True)

        if task_put.is_valid():
            task_put.save()
            return Response("updated")
        else:
            return Response(task_put.errors)
        
    elif request.method=="DELETE":

        task.delete()

        return Response("deleted")

        






        


