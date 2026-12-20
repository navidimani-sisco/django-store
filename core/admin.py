from django.contrib import admin
from .models import SiteSetting

# Register your models here.

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):

    list_display = (
        'site_name',
        'primary_color',
        'secondary_color',
        'font_family',
    )

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
        