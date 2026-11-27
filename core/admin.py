from django.contrib import admin

from .models import ContactMessage, EventSettings


@admin.register(EventSettings)
class EventSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not EventSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'name', 'kind', 'company', 'email', 'interest', 'handled')
    list_filter = ('handled', 'kind', 'interest')
    list_editable = ('handled',)
    search_fields = ('name', 'email', 'company', 'message')
    readonly_fields = ('kind', 'name', 'email', 'company', 'phone', 'interest', 'message', 'created_at')
