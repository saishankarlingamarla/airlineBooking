from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Flight
from .forms import BookingForm

def flight_list(request):
    flights = Flight.objects.all()
    return render(request, 'booking/flight_list.html', {'flights': flights})

def flight_detail(request, flight_id):
    flight = get_object_or_404(Flight, id=flight_id)
    return render(request, 'booking/flight_detail.html', {'flight': flight})

@login_required
def book_flight(request, flight_id):
    flight = get_object_or_404(Flight, id=flight_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.flight = flight
            booking.save()
            return redirect('confirmation')
    else:
        form = BookingForm()
    return render(request, 'booking/booking_form.html', {'flight': flight, 'form': form})

def confirmation(request):
    return render(request, 'booking/confirmation.html')
