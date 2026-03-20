from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Album, Photo, Tag


def index(request):
    featured = Photo.objects.filter(is_featured=True).select_related("album")[:6]
    recent = Photo.objects.select_related("album")[:16]
    albums = Album.objects.all()[:6]
    context = {
        "featured": featured,
        "recent": recent,
        "albums": albums,
        "total_photos": Photo.objects.count(),
        "total_albums": Album.objects.count(),
    }
    return render(request, "gallery/index.html", context)


def albums(request):
    album_list = Album.objects.all()
    return render(request, "gallery/albums.html", {"albums": album_list})


def album_detail(request, slug):
    album = get_object_or_404(Album, slug=slug)
    photos = album.photos.all()
    return render(request, "gallery/album_detail.html", {"album": album, "photos": photos})


def photos_all(request):
    tag_slug = request.GET.get("tag")
    photos = Photo.objects.select_related("album").all()
    current_tag = None
    if tag_slug:
        current_tag = get_object_or_404(Tag, slug=tag_slug)
        photos = photos.filter(tags=current_tag)
    tags = Tag.objects.all()
    return render(request, "gallery/photos.html", {
        "photos": photos,
        "tags": tags,
        "current_tag": current_tag,
    })


def photo_detail(request, slug):
    photo = get_object_or_404(Photo, slug=slug)
    if photo.album:
        siblings = list(photo.album.photos.values_list("slug", flat=True))
    else:
        siblings = list(Photo.objects.values_list("slug", flat=True))

    idx = list(siblings).index(slug) if slug in siblings else -1
    prev_photo = Photo.objects.get(slug=siblings[idx - 1]) if idx > 0 else None
    next_photo = Photo.objects.get(slug=siblings[idx + 1]) if 0 <= idx < len(siblings) - 1 else None

    return render(request, "gallery/photo_detail.html", {
        "photo": photo,
        "prev_photo": prev_photo,
        "next_photo": next_photo,
    })


def search(request):
    query = request.GET.get("q", "").strip()
    photos = []
    albums = []
    if query:
        photos = Photo.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tags__name__icontains=query)
        ).distinct().select_related("album")
        albums = Album.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        ).distinct()
    return render(request, "gallery/search.html", {
        "query": query,
        "photos": photos,
        "albums": albums,
    })
