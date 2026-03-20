from django.urls import path
from . import views

app_name = "gallery"

urlpatterns = [
    path("", views.index, name="index"),
    path("albums/", views.albums, name="albums"),
    path("albums/<slug:slug>/", views.album_detail, name="album_detail"),
    path("photos/", views.photos_all, name="photos"),
    path("photos/<slug:slug>/", views.photo_detail, name="photo_detail"),
    path("search/", views.search, name="search"),
]
