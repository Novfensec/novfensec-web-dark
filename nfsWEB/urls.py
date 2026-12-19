"""nfsWEB URL Configuration."""

from django.contrib import admin
from django.urls import include, path, re_path

admin.site.site_header = "Novfensec Inc."
admin.site.site_title = "Novfensec Inc."
admin.site.index_title = "Site Administration"

handler404 = "surface.views.errora"
handler403 = "surface.views.errorc"
handler400 = "surface.views.errorb"
handler500 = "surface.views.errord"

urlpatterns = [
    path("admin/", admin.site.urls),
    re_path(r"", include("surface.urls")),
]
