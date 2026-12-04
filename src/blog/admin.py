from django.contrib import admin
from .models import Categories, Livre

# admin.site.site_header = "Administration de ma bibliothèque des livres"
# admin.site.site_title = "Ma bibliothèque de isaac epulo"
# admin.site.index_title = "Gestion de ma bibliothèque"


@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "auteur",
        "date_publication",
        "disponible",
        "pages",
        "prix",
        "author",
    )
    list_filter = (
        "disponible",
        "auteur",
        "date_publication",
    )
    search_fields = ("titre", "auteur")

