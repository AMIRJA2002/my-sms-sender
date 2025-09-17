from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from django.utils.html import format_html

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("username", "email", "is_staff", "api_key_created_at", "show_api_key_action")
    readonly_fields = ("api_key_created_at",)

    def show_api_key_action(self, obj):
        return format_html(
            '<a class="button" href="{}">Regenerate API Key</a>',
            f"./{obj.pk}/regenerate_api_key/"
        )
    show_api_key_action.short_description = "API Key"
    show_api_key_action.allow_tags = True
