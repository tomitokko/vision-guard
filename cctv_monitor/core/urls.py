from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("monitor/", views.start_monitoring_view, name="start_monitoring"),
    path("monitor/<int:session_id>/status/", views.monitor_status_view, name="monitor_status"),
    path(
        "monitor/<int:session_id>/frame/<int:frame_number>/",
        views.frame_image_view,
        name="frame_image",
    ),
]
