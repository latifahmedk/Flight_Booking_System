from django.shortcuts import render, redirect, get_object_or_404
from .models import Flight, Booking
from django.db.models import Q

# --- Existing Flight Views ---

def home(request):
    q = request.GET.get('q')
    if q:
        all_data = Flight.objects.filter(
            Q(name__icontains=q),
            is_deleted=False
        )
    else:
        all_data = Flight.objects.filter(is_deleted=False)
    return render(request, 'home.html', {'key_data': all_data})

def add_flight(request):
    if request.method == 'POST':
        Flight.objects.create(
            name=request.POST['name'],
            num=request.POST['num'],
            source=request.POST['source'],
            destination=request.POST['destination'],
            departure_time=request.POST['departure_time'],
            date=request.POST['date'],
            price=request.POST['price']
        )
        return redirect('home')
    return render(request, 'add_flight.html')

def edit_flight(request, pk):
    flight = Flight.objects.get(id=pk)
    if request.method == 'POST':
        flight.name = request.POST['name']
        flight.num = request.POST['num']
        flight.source = request.POST['source']
        flight.destination = request.POST['destination']
        flight.departure_time = request.POST['departure_time']
        flight.date = request.POST['date']
        flight.price = request.POST['price']
        flight.save()
        return redirect('home')
    return render(request, 'edit_flight.html', {'flight': flight})

def delete_flight(request, pk):
    flight = Flight.objects.get(id=pk)
    if request.method == 'POST':
        flight.is_deleted = True 
        flight.save()
        return redirect('home')
    return render(request, 'delete_flight.html', {'flight': flight})

def profile(request):
    return render(request, 'profile.html') # Static profile since no auth

def support(request):
    return render(request,'support.html')


# --- NEW Booking Views ---

# ... inside views.py ...

def booking_form(request, pk):
    flight = get_object_or_404(Flight, id=pk)
    
    if request.method == 'POST':
        Booking.objects.create(
            flight=flight,
            passenger_name=request.POST['passenger_name'],
            passenger_email=request.POST['passenger_email'],
            passenger_age=request.POST['passenger_age'], # Save the Age
            status='Confirmed'
        )
        return redirect('booked_flights')
        
    return render(request, 'booking_form.html', {'data': flight})

def booked_flights(request):
    # Show only confirmed bookings
    bookings = Booking.objects.filter(status='Confirmed')
    return render(request, 'booked_flights.html', {'bookings': bookings})


def cancel_booking(request, pk):
    # Logic: Find booking -> Change status to 'Cancelled' -> Go to History
    booking = get_object_or_404(Booking, id=pk)
    if request.method == 'POST':
        booking.status = 'Cancelled'
        booking.save()
        return redirect('history')
    return redirect('booked_flights')


def history(request):
    # Show only Cancelled bookings
    cancelled_bookings = Booking.objects.filter(status='Cancelled')
    return render(request, 'history.html', {'bookings': cancelled_bookings})


def delete_booking_permanent(request, pk):
    # Logic: Find booking -> Delete from DB -> Reload History
    booking = get_object_or_404(Booking, id=pk)
    if request.method == 'POST':
        booking.delete()
        return redirect('history')
    return redirect('history')