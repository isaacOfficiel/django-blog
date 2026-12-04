from django import forms
from .models import Livre
from django.contrib.auth.models import User


class SignupForm(forms.Form):
    pseudo = forms.CharField(max_length=8)
    email = forms.EmailField()
    password = forms.CharField(min_length=6, widget=forms.PasswordInput)

    def clean_pseudo(self):
        pseudo = self.cleaned_data["pseudo"]
        if User.objects.filter(username=pseudo).exists():
            raise forms.ValidationError("Ce pseudo est déjà pris.")
        return pseudo
    












    
# class SignupForm(forms.ModelForm):
#     class Meta:
#         model = Livre
#         fields = ["titre", "auteur", "resume", "date_publication"]
