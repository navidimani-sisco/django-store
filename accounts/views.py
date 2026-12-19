from django.shortcuts import render, redirect
# from django.contrib.auth.forms import UserCreationForm
from .forms import RegistrationForm
from .models import Profile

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
