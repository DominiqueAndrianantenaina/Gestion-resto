from django.shortcuts import render, redirect
from .forms import ReservationForms
from .models import Reservation

# Create your views here.
def index(request):
    return render(request,"index.html")

def reservation(request):
    if request.method == 'POST':
        form = ReservationForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ok')
    else:
        form = ReservationForms()   
    context = {'form': form}
    return render(request,"reservation.html", context)

def ok(request):
    dernier = Reservation.objects.last()
    context = {'dernier': dernier}
    return render(request, "ok.html", context)