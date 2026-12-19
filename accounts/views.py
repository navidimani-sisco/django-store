from django.shortcuts import render, redirect
# from django.contrib.auth.forms import UserCreationForm
from .forms import RegistrationForm
from .models import Profile
from .forms import ProfileForm

from django.contrib.auth.decorators import login_required

# Create your views here.

def register(request):
    if request.user.is_authenticated:
        return redirect('/accounts/profile')
    if request.method == 'POST':
        # form = UserCreationForm(request.POST)
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(
                user=user,
                phone=form.cleaned_data['phone'],
                image=form.cleaned_data['image']
            )
            return redirect('accounts:login')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {
        'form': form
    })

@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )
    edit_mode = request.GET.get('edit') == '1'

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            profile.phone = form.cleaned_data['phone']

            if form.cleaned_data['image']:
                profile.image = form.cleaned_data['image']

            profile.save()

            return redirect('accounts:profile')

    else:
        form = ProfileForm(
            instance=request.user,
            initial={
                'phone': profile.phone,
            }
        )

    return render(
        request,
        'profile.html',
        {
            'profile': profile,
            'form': form,
            'edit_mode': edit_mode or request.method == 'POST',
        }
    )
