# from django.views import View
from django.contrib import messages
from blog.models import Livre #ici nous importons le modele livre

from django.views.generic import TemplateView, View
from .forms import SignupForm
from django.views.generic import ListView,TemplateView,DetailView,CreateView,UpdateView,DeleteView
from django.shortcuts import render, redirect
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin



class AccueilView(TemplateView):
    template_name = "accueil.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["titre"] = "bienvenu dans votre bibliotheque en ligne"
        context["titra"] = "bonne visite ! parcourez les livres, ajouterz les votres et gerez votre compte en quelques clics."
        return context





class livrelistview(LoginRequiredMixin ,ListView):
    model = Livre
    template_name = "livre.html"
    context_object_name = "livre"
    allow_empty = True

    def get_queryset(self):
       if self.request.user.is_superuser:
        return Livre.objects.all()
       return Livre.objects.filter(disponible=True)

    



class LivreDetailView(LoginRequiredMixin ,DetailView):
    model = Livre
    template_name = "livre_detail.html"
    context_object_name = "livre"






class LivreCreateView(LoginRequiredMixin ,CreateView):
    model = Livre
    fields = ["titre", "auteur", "date_publication", "resume", "pages", "prix", "categorie", "disponible"]
    template_name =  "ajouter.html"
    success_url = "/livre"   #permet de revenir sur la page de livre quand le livre est creer 
    success_message = "merci votre livre a bien été créé !!! "







class LivreUpdateView(LoginRequiredMixin ,UpdateView): #modifier ou mettre a jour un livre
    model = Livre
    fields = ["titre", "auteur", "resume", "date_publication"]
    template_name = "modifier.html"
    success_url = "/livre"
    success_message = "votre livre a  été modifier avec succes !!"






class LivreDeleteView(LoginRequiredMixin ,DeleteView):
    model = Livre
    template_name = "confirme_delete.html"
    success_url = "/livre"
    success_message = "votre livre a  été supprimer avec succes  !! "






class CompteView(LoginRequiredMixin, TemplateView):
    template_name = "compte.html"











from django.contrib.auth.models import User

class inscriptionview(View):
    def get(self, request):
        form = SignupForm()
        return render(request, "signup.html", {"form": form})

    def post(self, request):
        form = SignupForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data
            User.objects.create_user(
                username=data["pseudo"],
                email=data["email"],
                password=data["password"],
            )
            messages.success(request, "Merci, votre inscription est validée !")
            return redirect("accueil")
        return render(request, "signup.html", {"form": form})
































