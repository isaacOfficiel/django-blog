
from django.db import models
from django.contrib.auth.models import User


class Categories(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField() #indique a django que ce champs contiendra un slug

class Livre(models.Model): 
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    categories = models.ManyToManyField(Categories)#ici je relie le champs categories a la classe categories grace a ManyTomanyField
    titre = models.CharField(max_length=150)
    auteur = models.CharField(max_length=100)
    date_publication = models.DateField()
    disponible = models.BooleanField(default=True)
    resume = models.TextField()
    pages = models.IntegerField()
    prix = models.DecimalField(max_digits=6, decimal_places=2)
    categorie = models.CharField(max_length=100) 
    image = models.ImageField(blank=True, upload_to='blog')

    # def publish_string(self):
    #     if self.disponible:
    #         return "l'article est publier "
    #     return "l'article est inaccessible"
    
    def __str__(self):
       return self.titre