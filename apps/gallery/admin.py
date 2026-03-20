from django.contrib import admin
from .models import Album, Photo, Tag


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 0
    fields = ["title", "image", "is_featured"]
    readonly_fields = ["width", "height"]


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ["name", "photo_count", "created_at"]
    prepopulated_fields = {"slug": ("name",)}
    inlines = [PhotoInline]


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ["title", "album", "is_featured", "orientation", "created_at"]
    list_filter = ["album", "is_featured", "tags"]
    search_fields = ["title", "description"]
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ["tags"]
    readonly_fields = ["width", "height", "orientation"]
