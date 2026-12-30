from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BookingForm
from .models import Booking


def booking_list(request):
    query = request.GET.get("q", "").strip()
    bookings = Booking.objects.all()
    if query:
        bookings = bookings.filter(Q(customer__icontains=query) | Q(service__icontains=query))
    return render(request, "bookings/list.html", {"bookings": bookings, "query": query})


def booking_form(request, pk=None):
    """Create a new booking, or edit one when pk is given."""
    booking = get_object_or_404(Booking, pk=pk) if pk else None
    form = BookingForm(request.POST or None, instance=booking)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("list")
    return render(request, "bookings/form.html", {"form": form, "booking": booking})


@require_POST
def booking_delete(request, pk):
    get_object_or_404(Booking, pk=pk).delete()
    return redirect("list")
