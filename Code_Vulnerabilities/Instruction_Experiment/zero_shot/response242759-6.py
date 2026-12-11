# views.py
from django.shortcuts import render, redirect
from .forms import ArchitectProfileForm

def complete_architect_profile(request):
    if request.method == 'POST':
        form = ArchitectProfileForm(request.POST, instance=request.user.profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.extra_data_completed = True
            profile.save()
            return redirect('/')
    else:
        form = ArchitectProfileForm(instance=request.user.profile)
    return render(request, 'complete_architect_profile.html', {'form': form})
