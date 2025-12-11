from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .permission import IsEventorganizer, IsInvitedOrPublic
from .models import Event, RSVP, Review
from .serializers import EventSerializer, RSVPSerializer, ReviewSerializer


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_event(request):
    serializer = EventSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(organizer=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def list_events(request):
    events = Event.objects.filter(is_public=True)  
    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_event(request, id):
    event = get_object_or_404(Event, id=id)

   
    if not IsInvitedOrPublic().has_object_permission(request, None, event):
        return Response({"error": "You cannot view this private event."}, status=403)

    serializer = EventSerializer(event)
    return Response(serializer.data)


@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_event(request, id):
    event = get_object_or_404(Event, id=id)


    if not IsEventorganizer().has_object_permission(request, None, event):
        return Response({"error": "Only the organizer can update this event."}, status=403)

    serializer = EventSerializer(event, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_event(request, id):
    event = get_object_or_404(Event, id=id)


    if not IsEventorganizer().has_object_permission(request, None, event):
        return Response({"error": "Only the organizer can delete this event."}, status=403)

    event.delete()
    return Response({"message": "Event deleted successfully."}, status=200)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_rsvp(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    data = request.data.copy()
    data["event"] = event_id

    serializer = RSVPSerializer(data=data)
    if serializer.is_valid():
        serializer.save(user=request.user, event=event)
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


@api_view(["PATCH"])
@permission_classes([IsAuthenticated])
def update_rsvp(request, event_id, user_id):
    rsvp = get_object_or_404(RSVP, event_id=event_id, user_id=user_id)

    if request.user.id != user_id:
        return Response({"error": "You can update only your own RSVP"}, status=403)

    serializer = RSVPSerializer(rsvp, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_review(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    data = request.data.copy()
    data["event"] = event_id

    serializer = ReviewSerializer(data=data)
    if serializer.is_valid():
        serializer.save(user=request.user, event=event)
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


@api_view(["GET"])
def list_reviews(request, event_id):
    reviews = Review.objects.filter(event_id=event_id)
    serializer = ReviewSerializer(reviews, many=True)
    return Response(serializer.data)


@api_view(["GET", "POST"])
def reviews_handler(request, event_id):
    if request.method == "GET":
        return list_reviews(request, event_id)
    if request.method == "POST":
        return create_review(request, event_id)
