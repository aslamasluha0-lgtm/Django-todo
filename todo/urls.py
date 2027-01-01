from django.urls import path
from . import views

urlpatterns=[
    path('mark_done/<int:id>',views.mark_done,name='mark_done'),
    path('add_task',views.add_task,name='add_task'),
    path('delete_task/<int:id>',views.delete_task,name='delete_task'),
    path('edit_task/<int:id>',views.edit_task,name='edit_task'),
    path('mark_undone/<int:id>',views.mark_undone,name='mark_undone')
]