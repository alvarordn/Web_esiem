from django.contrib import admin

from .models import ContactMessage, EventSettings, StudentVolunteer


@admin.register(EventSettings)
class EventSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not EventSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'name', 'kind', 'company', 'email', 'handled')
    list_filter = ('handled', 'kind')
    list_editable = ('handled',)
    search_fields = ('name', 'email', 'company', 'message')
    readonly_fields = ('kind', 'name', 'email', 'company', 'phone', 'message', 'created_at')


@admin.register(StudentVolunteer)
class StudentVolunteerAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'name', 'email', 'phone', 'degree', 'course', 'availability', 'previous_editions',
                    'handled')
    list_filter = ('edition', 'handled', 'course', 'availability', 'previous_editions')
    list_editable = ('handled',)
    search_fields = ('name', 'email', 'degree', 'comments')
    readonly_fields = ('edition', 'created_at')
