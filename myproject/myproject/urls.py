from django.contrib import admin
from django.urls import path, include
from taskboard import views as taskboard_views
from LAB1_hobby import views as lab1_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('taskboard/', taskboard_views.taskboard_page, name='taskboard_page'),
    path('api/tasks/', taskboard_views.tasks_collection_api, name='tasks_collection_api'),
    path('api/tasks/<int:task_id>/', taskboard_views.task_detail_api, name='task_detail_api'),
    path('api/items/', lab1_views.lab1_api_items, name='api_items'),
    path('', include('mainapp.urls')),  # Główna strona
    path('lab1/', include('LAB1_hobby.urls')),  # LAB1 + LAB2 + LAB4 API
]
