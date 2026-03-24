from .models import UserProfile


def current_role(request):
    role = ""
    user = getattr(request, "user", None)
    if user and user.is_authenticated:
        try:
            role = user.profile.role
        except UserProfile.DoesNotExist:
            role = ""
    return {"current_role": role}
