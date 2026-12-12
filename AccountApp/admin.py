from django.contrib import admin
from .models import Speciality
from .models import Patient
from .models import Doctor,User
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.models import Appointment

# Register your models here.
class SpecialityAdmin(admin.ModelAdmin):
    list_display=('id','name',)
    search_fields=('name',)
    ordering=('name',)
    list_filter=('name',)

#admin.TabularInline(comme tab) ou bien admin.stacked.inline (aff vert)
class AppointmentInline(admin.TabularInline):
    model = Appointment
    extra = 1
    readonly_fields = ('created_at', 'updated_at')




class PatientAdmin(admin.ModelAdmin):
    inlines = (AppointmentInline,)

    list_display = ("cin", "last_name", "first_name", "phone")

    fieldsets = (
        ("Compte", {
            "fields": (
                "username",
                "first_name",
                "last_name",
                "email",
                "password",
            )
        }),
        ("Patient", {
            "fields": (
                "cin",
                "DOB",
                "phone",
            )
        }),
    )



admin.site.register(Speciality,SpecialityAdmin)
admin.site.register(Patient,PatientAdmin)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "license_number", "phone")
    list_filter = ("specialities",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name",)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    #add_fieldsets = UserAdmin.add_fieldsets + (
    #("Information", {"fields": ("first_name", "last_anme", "email")}),
    #)
    
    fieldsets = (
        ("Information", {
            "fields": ("first_name", "last_name", "email")
        }),
        ("Credentials", {
            "fields": ("username", "password")
        }),
    )

    actions = ("add_staff",)

    @admin.action(description="Add selected users to staff")
    def add_staff(self, request, queryset):
        updated = queryset.update(is_staff=True)
        self.message_user(
            request,
            f"{updated} user(s) were successfully added"
        )







