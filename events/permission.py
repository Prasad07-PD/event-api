from rest_framework.permissions import BasePermission

class IsEventorganizer(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ("GET","HEAD","OPTIONS"):
            return True
        return obj.organizer == request.user
    

class IsInvitedOrPublic(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not obj.is_private:
            return True
        return obj.invited_users.filter(id=request.user.id).exists()