from django.contrib import admin
from django.utils.html import format_html

from .models import ContactMessage, Education, Experience, Profile, Project, Skill


def _thumb(file_field, size=90, radius="10px"):
    if file_field:
        return format_html(
            '<img src="{}" style="height:{}px;width:{}px;object-fit:cover;border-radius:{};">',
            file_field.url, size, size, radius,
        )
    return "(seidauk iha foto)"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "title", "email", "phone")
    readonly_fields = ("photo_preview",)
    fieldsets = (
        ("Identidade", {"fields": ("full_name", "title", "photo", "photo_preview", "short_intro")}),
        ("About Me", {"fields": ("biography", "about_description", "birth_date", "place_of_birth")}),
        ("Kontaktu", {"fields": ("email", "phone", "github_url", "linkedin_url", "cv")}),
    )

    @admin.display(description="Previu foto")
    def photo_preview(self, obj):
        return _thumb(obj.photo, 120, "16px") if obj and obj.pk else "Upload foto, depois klik Save."

    def has_add_permission(self, request):
        # Perfil iha de'it ida.
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("institution", "level", "start_year", "end_year")
    search_fields = ("institution", "level")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "level")
    list_editable = ("level",)
    search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("thumb", "title", "technologies", "link", "created_at")
    list_display_links = ("thumb", "title")
    search_fields = ("title", "technologies")
    readonly_fields = ("thumb",)

    @admin.display(description="Foto")
    def thumb(self, obj):
        return _thumb(obj.image, 48, "8px") if obj.image else "-"


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("position", "organization", "start_date", "end_date")
    search_fields = ("position", "organization")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    actions = ["mark_read", "mark_unread"]

    def has_add_permission(self, request):
        return False

    @admin.action(description="Marka hanesan 'lee ona'")
    def mark_read(self, request, queryset):
        queryset.update(is_read=True)

    @admin.action(description="Marka hanesan 'seidauk lee'")
    def mark_unread(self, request, queryset):
        queryset.update(is_read=False)
