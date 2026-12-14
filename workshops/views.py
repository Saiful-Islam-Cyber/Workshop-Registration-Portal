import re
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegistrationForm
from .models import Registration, Workshop

def workshop_catalog(request):
    query = request.GET.get('q', '').strip()
    workshops_qs = Workshop.objects.all()

    if query:
        workshops_qs = workshops_qs.filter(
            Q(title__icontains=query) | Q(workshop_code__icontains=query)
        )

    paginator = Paginator(workshops_qs, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
    }
    return render(request, 'workshops/catalog.html', context)

def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    return render(request, 'workshops/workshop_detail.html', {'workshop': workshop})

def register_workshop(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        submitted_ws_id = request.POST.get('workshop')
        closed_workshop_error = False
        if submitted_ws_id and submitted_ws_id.isdigit():
            ws = Workshop.objects.filter(pk=int(submitted_ws_id)).first()
            if ws and not ws.registration_open:
                closed_workshop_error = True

        if form.is_valid():
            registration = form.save()
            return redirect('workshops:register_success', registration_id=registration.registration_id)
        elif closed_workshop_error:
            form.add_error('workshop', 'Registration is closed for the selected workshop.')
    else:
        initial_data = {}
        workshop_param = request.GET.get('workshop')
        if workshop_param and workshop_param.isdigit():
            workshop = Workshop.objects.filter(pk=int(workshop_param), registration_open=True).first()
            if workshop:
                initial_data['workshop'] = workshop
        form = RegistrationForm(initial=initial_data)

    return render(request, 'workshops/register.html', {'form': form})

def register_success(request, registration_id):
    registration = get_object_or_404(Registration, registration_id=registration_id.upper())
    return render(request, 'workshops/register_success.html', {'registration': registration})

def registration_status(request):
    registration = None
    error_message = None
    entered_id = ''

    if request.method == 'POST':
        entered_id = request.POST.get('registration_id', '').strip()
        normalized_id = entered_id.upper()

        if not entered_id:
            error_message = "Please enter your registration ID."
        elif not re.match(r'^REG-[0-9A-F]{8}$', normalized_id):
            error_message = "Invalid format. A valid registration ID looks like REG-A7C9D2F1 (12 characters)."
        else:
            registration = Registration.objects.select_related('workshop').filter(
                registration_id=normalized_id
            ).first()
            if not registration:
                error_message = f"No registration found with ID '{normalized_id}'. Please double-check and try again."

    context = {
        'registration': registration,
        'error_message': error_message,
        'entered_id': entered_id,
    }
    return render(request, 'workshops/status_check.html', context)
