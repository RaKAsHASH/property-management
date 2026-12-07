from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "is_staff", "is_superuser", "is_active")
    search_fields = ("email",)
    ordering = ("email",)
    readonly_fields = ("password", "last_login", "date_joined")


# admin.site.register(User, UserAdmin)