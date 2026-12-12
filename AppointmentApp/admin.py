from django.contrib import admin

# Register your models here.
from django.utils import timezone
from datetime import timedelta
from .models import Appointment


class AppointmentDateFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "date"

    def lookups(self, request, model_admin):
        return [
            ("today", "Aujourd'hui"),
            ("week", "Cette semaine"),
            ("month", "Ce mois"),
            ("past", "Rendez-vous passés"),
            ("future", "Rendez-vous futurs"),
        ]

    def queryset(self, request, queryset):
        now = timezone.now()

        if self.value() == "today":
            return queryset.filter(appointment_date__date=now.date())

        if self.value() == "week":
            start_week = now - timedelta(days=now.weekday())
            start_week = start_week.replace(
                hour=0, minute=0, second=0, microsecond=0
            )
            end_week = start_week + timedelta(days=7)

            return queryset.filter(
                appointment_date__gte=start_week,
                appointment_date__lt=end_week
            )

        if self.value() == "month":
            return queryset.filter(
                appointment_date__year=now.year,
                appointment_date__month=now.month
            )

        if self.value() == "past":
            return queryset.filter(appointment_date__lt=now)

        if self.value() == "future":
            return queryset.filter(appointment_date__gte=now)

        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "appointment_date",
        "status",
        "doctor",
        "patient",
    )

    list_filter = (
        "status",
        AppointmentDateFilter,
    )

    ordering = ("appointment_date",)

