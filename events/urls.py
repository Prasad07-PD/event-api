from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("events/", views.list_events, name="list-events"),
    path("events/create/", views.create_event, name="create-event"),
    path("events/<int:id>/", views.get_event, name="event-details"),
    path("events/<int:id>/update/", views.update_event, name="update-event"),
    path("events/<int:id>/delete/", views.delete_event, name="delete-event"),
    path("events/<int:event_id>/rsvp/", views.create_rsvp, name="create-rsvp"),
    path("events/<int:event_id>/rsvp/<int:user_id>/", views.update_rsvp, name="update-rsvp"),
    path("events/<int:event_id>/reviews/", views.reviews_handler, name="event-reviews"),
]
