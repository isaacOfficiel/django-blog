from django.urls import path
from . import views



urlpatterns = [
    path("", views.AccueilView.as_view(), name="accueil"),
     path("Apropos/", views.AccueilView.as_view(template_name="Apropos.html"), name="apropos"),
    path("livre/", views. livrelistview.as_view(template_name="livre.html"), name="livre"),
    path("signup/", views.inscriptionview.as_view(), name="signup"),
     path("compte/", views.CompteView.as_view(), name="compte"),

    path("livre/<int:pk>/", views.LivreDetailView.as_view(), name="livre_detail"), #ce lien montre le detail de chaque livre
    path("livre/ajouter/", views.LivreCreateView.as_view(), name="livre_ajouter"), #ce lien permet d'ouvrir une page qui permet d'ajouter un nouveau livre
    path("livre/<int:pk>/modifier/", views.LivreUpdateView.as_view(), name="livre_modifier"),
    path("livre/<int:pk>/supprimer",views.LivreDeleteView.as_view(), name="livre_supprimer"),

]







