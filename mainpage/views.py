from django.shortcuts import render, redirect
from mainpage import forms, models


# Create your views here.
def main(request):
    return render(request, 'main.html',)

def form(request):
    form = forms.AchievementsForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('mainpage:main')

    return render(request, 'forms.html', {'form': form})