from django.urls import path
from .views import *

urlpatterns = [
    path('details/',StudentAPI.as_view()),
    path('details/<int:student_id>/',StudentAPI.as_view()),

    path('task/',taskserializer.as_view()),
    path('task/<int:task_id>/',taskserializer.as_view()),
    #path('task/<int:task_id>/',taskbyid.as_view())

    path('rank/',RankSheetView.as_view()),
    path('rank/<int:id>/',RankSheetView.as_view()),

    path('task_by_get/',task_get_post),
    path('task_by_get/<int:id>/',get_update_delete)
]
