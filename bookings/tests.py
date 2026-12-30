from django.test import TestCase

from .models import Booking


class BookingTests(TestCase):
    def setUp(self):
        self.data = {"customer": "Asha", "service": "Plumbing", "date": "2027-01-15", "status": "pending"}

    def test_create_edit_search_delete(self):
        self.client.post("/new/", self.data)
        booking = Booking.objects.get()
        self.client.post(f"/{booking.pk}/edit/", {**self.data, "status": "confirmed"})
        booking.refresh_from_db()
        self.assertEqual(booking.status, "confirmed")
        self.assertContains(self.client.get("/?q=plumb"), "Asha")
        self.client.post(f"/{booking.pk}/delete/")
        self.assertEqual(Booking.objects.count(), 0)

    def test_invalid_form_is_not_saved(self):
        self.client.post("/new/", {**self.data, "customer": ""})
        self.assertEqual(Booking.objects.count(), 0)
