from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("calendar/", views.calendar_view, name="calendar"),
    path("profile/", views.profile_view, name="profile"),
    path("subjects/", views.subjects, name="subjects"),
    path("subjects/create/", views.create_subject, name="create_subject"),
    path("subjects/<int:subject_id>/delete/", views.delete_subject, name="delete_subject"),
    path("subjects/<int:subject_id>/", views.subject_detail, name="subject_detail"),
    path("subjects/<int:subject_id>/assignments/create/", views.create_assignment, name="create_assignment"),
    path("assignments/<int:assignment_id>/toggle/", views.toggle_assignment, name="toggle_assignment"),
    path("assignments/<int:assignment_id>/edit/", views.edit_assignment, name="edit_assignment"),
    path("assignments/<int:assignment_id>/delete/", views.delete_assignment, name="delete_assignment"),
]