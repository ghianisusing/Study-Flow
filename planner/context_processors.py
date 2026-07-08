from .models import UserProfile


def app_profile(request):
    if not request.user.is_authenticated:
        return {"app_profile": None}

    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    return {"app_profile": profile}
