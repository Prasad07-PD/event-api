from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Userprofile , Review , RSVP , Event

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User 
        fields = ["id" ,"username" , "gmail"]

#Class Userprofileserializer

class UserProfileserializer(serializers.ModelSerializer):
    user = UserSerializer(read_only = True)
    class Meta:
        model = Userprofile
        fields = ["id" , "user" ,"bio" , "location" , "full_name" , "profile_picture"]

# Class Eventserializer

class EventSerializer(serializers.ModelSerializer):
    organizer = UserSerializer(read_only=True)

    class Meta:
        model = Event
        fields = [
            "id",
            "organizer",
            "title",
            "description",
            "location",
            "start_time",
            "end_time",
            "is_public",
            "created_at",
            "updated_at",
        ]

        

#class rsvpserializer
class RSVPSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = RSVP
        fields = ["id", "event", "user", "status", "created_at"]

    def validate_status(self, value):
        valid_choices = ["Going", "Maybe", "Not Going"]
        if value not in valid_choices:
            raise serializers.ValidationError("Invalid RSVP status.")
        return value

#Class reviewserializer
class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ["id", "event", "user", "rating", "comment", "created_at"]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value