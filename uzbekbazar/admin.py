from django.contrib import admin
from .models import CustomUser, Profile


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'username', 'is_staff', 'is_active')
    list_display_links = ('id', 'email')
    search_fields = ('email', 'username')
    list_filter = ('is_staff', 'is_active')
    ordering = ('-id',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'full_name', 'phone_number', 'user_type')
    list_display_links = ('id', 'user')
    search_fields = ('full_name', 'user__email', 'phone_number')
    list_filter = ('user_type',)
    ordering = ('-id',)