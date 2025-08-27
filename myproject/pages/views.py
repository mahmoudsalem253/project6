from django.shortcuts import render
from .models import profile

# Create your views here.
def profiles (request):
    return render(request,'profile/profile.html',{ 'profiles': profile.objects.get(name='Mahmoud')})