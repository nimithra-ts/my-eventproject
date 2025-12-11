from django.contrib import admin
from django.urls import path
from adminapp import views
from django.contrib.auth.models import User


if not User.objects.filter(is_superuser=True).exists():
    User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password="admin123"
    )
    print("Superuser created: admin / admin123")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('register/teacher/', views.register_teacher, name="register_teacher"),
    path('register/student/', views.register_student, name="register_student"),
    path('register/parent/', views.register_parent, name="register_parent"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
    path("teacher/dashboard/", views.teacher_dashboard, name="teacher_dashboard"),
    path("adminpanel/dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("parent/dashboard/", views.parent_dashboard, name="parent_dashboard"),
    path('createevent/', views.create_event, name='createevent'),
    path('browse/', views.browse_view, name='browse'),
    path('event-admin/event/<int:event_id>/approve/', views.approve_event, name="approve_event"),
    path('event-admin/event/<int:event_id>/reject/', views.reject_event, name="reject_event"),
    path('register_event/<int:event_id>/', views.student_register, name="student_register"),
    path('admin_manage/', views.admin_manage, name="admin_manage"),
    path('admin/event/<int:event_id>/edit/', views.edit_event, name="edit_event"),
    path('admin/event/<int:event_id>/delete/', views.delete_event, name="delete_event"),
    path('admin/event/<int:event_id>/registrations/', views.view_registrations, name="view_registrations"),
    path('admin/venue/', views.venue_allocation_page, name="venue_allocation"),
    path('admin/venue/<int:venue_id>/edit/', views.edit_venue, name="edit_venue"),
    path('admin/venue/<int:venue_id>/delete/', views.delete_venue, name="delete_venue"),
    path("event-admin/resource/", views.resource_allocation_page, name="resource_allocation"),
    path("event-admin/resource/<int:resource_id>/edit/", views.edit_resource, name="edit_resource"),
    path("event-admin/resource/<int:resource_id>/delete/", views.delete_resource, name="delete_resource"),
    path('student_feedback/', views.feedback_page, name="student_feedback"),
    path('student_feedback/submit/<int:event_id>/', views.submit_feedback, name="submit_feedback"),
    path('my_reg/', views.my_reg, name="my_reg"),
    path("teacher/material/upload/", views.teacher_upload_material, name="teacher_upload_material"),
    path("teacher/material/delete/<int:material_id>/", views.teacher_delete_material, name="delete_material"),
]
