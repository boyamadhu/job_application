from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.core.paginator import Paginator

from .models import JobApplication
from .forms import JobApplicationForm, SignUpForm


def signup_view(request):
    """Register a new user, log them in immediately, send to dashboard."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created! Welcome aboard.")
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'tracker/signup.html', {'form': form})


@login_required
def dashboard_view(request):
    """Main dashboard: stats + recent applications + due follow-ups."""
    applications = JobApplication.objects.filter(user=request.user)

    status_counts = applications.values('status').annotate(count=Count('status'))
    status_map = {row['status']: row['count'] for row in status_counts}

    total = applications.count()
    due_followups = [app for app in applications if app.is_followup_due]

    context = {
        'total': total,
        'status_map': status_map,
        'recent_applications': applications[:5],
        'due_followups': due_followups,
    }
    return render(request, 'tracker/dashboard.html', context)


@login_required
def application_list_view(request):
    """List all applications for the logged-in user, with search + status filter."""
    applications = JobApplication.objects.filter(user=request.user)

    query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()

    if query:
        applications = applications.filter(
            Q(company_name__icontains=query) | Q(role__icontains=query)
        )
    if status_filter:
        applications = applications.filter(status=status_filter)

    paginator = Paginator(applications, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'status_filter': status_filter,
        'status_choices': JobApplication.STATUS_CHOICES,
    }
    return render(request, 'tracker/application_list.html', context)


@login_required
def application_detail_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    return render(request, 'tracker/application_detail.html', {'application': application})


@login_required
def application_create_view(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, "Application added.")
            return redirect('application_list')
    else:
        form = JobApplicationForm()
    return render(request, 'tracker/application_form.html', {'form': form, 'mode': 'Add'})


@login_required
def application_update_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, "Application updated.")
            return redirect('application_detail', pk=pk)
    else:
        form = JobApplicationForm(instance=application)
    return render(request, 'tracker/application_form.html', {'form': form, 'mode': 'Edit'})


@login_required
def application_delete_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        application.delete()
        messages.success(request, "Application deleted.")
        return redirect('application_list')
    return render(request, 'tracker/application_confirm_delete.html', {'application': application})
