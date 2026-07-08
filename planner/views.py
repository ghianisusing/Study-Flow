from calendar import Calendar, month_name
from datetime import timedelta

from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import RegisterForm, UserProfileForm, UserUpdateForm
from .models import Assignment, Subject, UserProfile


def get_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


@login_required
def index(request):
    subjects = Subject.objects.filter(user=request.user).order_by("name")
    assignments = Assignment.objects.filter(subject__user=request.user).select_related(
        "subject"
    )

    completed = assignments.filter(completed=True).count()
    pending = assignments.filter(completed=False).count()
    total = assignments.count()
    progress = int((completed / total) * 100) if total else 0

    today = timezone.localdate()
    profile = get_profile(request.user)
    due_limit = today + timedelta(days=profile.due_soon_days)

    due_soon = assignments.filter(
        completed=False,
        due_date__gte=today,
        due_date__lte=due_limit,
    ).order_by("due_date")[:6]

    overdue_count = assignments.filter(completed=False, due_date__lt=today).count()

    chart_rows = []
    for subject in subjects:
        subject_assignments = subject.assignments.all()
        subject_total = subject_assignments.count()
        subject_completed = subject_assignments.filter(completed=True).count()
        subject_pending = subject_total - subject_completed
        percent = int((subject_completed / subject_total) * 100) if subject_total else 0
        chart_rows.append(
            {
                "subject": subject,
                "total": subject_total,
                "completed": subject_completed,
                "pending": subject_pending,
                "percent": percent,
            }
        )

    context = {
        "subject_count": subjects.count(),
        "assignment_count": total,
        "completed_count": completed,
        "pending_count": pending,
        "overdue_count": overdue_count,
        "progress": progress,
        "assignments": assignments.order_by("due_date")[:5],
        "due_soon": due_soon,
        "due_soon_days": profile.due_soon_days,
        "chart_rows": chart_rows,
    }

    return render(request, "planner/index.html", context)


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.get_or_create(user=user)
            auth_login(request, user)
            return redirect("index")
    else:
        form = RegisterForm()

    return render(request, "planner/register.html", {"form": form})


def login_view(request):
    message = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user:
            UserProfile.objects.get_or_create(user=user)
            auth_login(request, user)
            return redirect("index")

        message = "Invalid username or password."

    return render(request, "planner/login.html", {"message": message})


def logout_view(request):
    logout(request)
    return redirect("index")


@login_required
def subjects(request):
    subjects = (
        Subject.objects.filter(user=request.user)
        .annotate(assignment_total=Count("assignments"))
        .order_by("name")
    )
    return render(request, "planner/subjects.html", {"subjects": subjects})


@login_required
def create_subject(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        color = request.POST.get("color")

        if name and color:
            Subject.objects.create(name=name, color=color, user=request.user)

    return redirect("subjects")


@login_required
def delete_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id, user=request.user)

    if request.method == "POST":
        subject.delete()

    return redirect("subjects")


@login_required
def subject_detail(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id, user=request.user)
    assignments = subject.assignments.all().order_by("due_date", "title")

    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "all")
    sort = request.GET.get("sort", "due_asc")
    today = timezone.localdate()

    if query:
        assignments = assignments.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )

    if status == "pending":
        assignments = assignments.filter(completed=False)
    elif status == "completed":
        assignments = assignments.filter(completed=True)
    elif status == "overdue":
        assignments = assignments.filter(completed=False, due_date__lt=today)
    elif status == "due_soon":
        assignments = assignments.filter(
            completed=False,
            due_date__gte=today,
            due_date__lte=today
            + timedelta(days=get_profile(request.user).due_soon_days),
        )

    sort_options = {
        "due_asc": ("due_date", "title"),
        "due_desc": ("-due_date", "title"),
        "title": ("title",),
        "created": ("-created_at",),
    }
    assignments = assignments.order_by(*sort_options.get(sort, sort_options["due_asc"]))

    paginator = Paginator(assignments, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    query_params = request.GET.copy()
    query_params.pop("page", None)

    context = {
        "subject": subject,
        "assignments": page_obj.object_list,
        "page_obj": page_obj,
        "query": query,
        "status": status,
        "sort": sort,
        "query_params": query_params.urlencode(),
        "today": today,
    }

    return render(request, "planner/subject_detail.html", context)


@login_required
def create_assignment(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id, user=request.user)

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        due_date = request.POST.get("due_date")

        if title and due_date:
            Assignment.objects.create(
                subject=subject,
                title=title,
                description=request.POST.get("description", ""),
                due_date=due_date,
            )

    return redirect("subject_detail", subject_id=subject.id)


@login_required
def toggle_assignment(request, assignment_id):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=400)

    assignment = get_object_or_404(
        Assignment, id=assignment_id, subject__user=request.user
    )
    assignment.completed = not assignment.completed
    assignment.save(update_fields=["completed"])

    return JsonResponse({"completed": assignment.completed})


@login_required
def edit_assignment(request, assignment_id):
    assignment = get_object_or_404(
        Assignment, id=assignment_id, subject__user=request.user
    )

    if request.method == "POST":
        assignment.title = request.POST.get("title")
        assignment.description = request.POST.get("description", "")
        assignment.due_date = request.POST.get("due_date")
        assignment.save()
        return redirect("subject_detail", subject_id=assignment.subject.id)

    return render(request, "planner/edit_assignment.html", {"assignment": assignment})


@login_required
def delete_assignment(request, assignment_id):
    assignment = get_object_or_404(
        Assignment, id=assignment_id, subject__user=request.user
    )
    subject_id = assignment.subject.id

    if request.method == "POST":
        assignment.delete()

    return redirect("subject_detail", subject_id=subject_id)


@login_required
def calendar_view(request):
    today = timezone.localdate()
    year = int(request.GET.get("year", today.year))
    month = int(request.GET.get("month", today.month))

    if month < 1:
        month = 12
        year -= 1
    elif month > 12:
        month = 1
        year += 1

    first_day = timezone.datetime(year, month, 1).date()
    next_month = month + 1
    next_year = year
    if next_month > 12:
        next_month = 1
        next_year += 1
    last_day = timezone.datetime(next_year, next_month, 1).date() - timedelta(days=1)

    assignments = (
        Assignment.objects.filter(
            subject__user=request.user,
            due_date__gte=first_day,
            due_date__lte=last_day,
        )
        .select_related("subject")
        .order_by("due_date", "title")
    )

    assignments_by_day = {}
    for assignment in assignments:
        assignments_by_day.setdefault(assignment.due_date.day, []).append(assignment)

    weeks = []
    for week in Calendar(firstweekday=6).monthdayscalendar(year, month):
        weeks.append(
            [
                {"day": day, "assignments": assignments_by_day.get(day, [])}
                for day in week
            ]
        )

    context = {
        "weeks": weeks,
        "month_name": month_name[month],
        "month": month,
        "year": year,
        "prev_month": month - 1,
        "prev_year": year,
        "next_month": month + 1,
        "next_year": year,
        "today": today,
    }

    return render(request, "planner/calendar.html", context)


@login_required
def profile_view(request):
    profile = get_profile(request.user)

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect("profile")
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=profile)

    return render(
        request,
        "planner/profile.html",
        {"user_form": user_form, "profile_form": profile_form},
    )
