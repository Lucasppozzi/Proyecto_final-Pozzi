from django import forms

class AutorForm(forms.Form):
    nombre = forms.CharField(max_length=30)
    apellido = forms.CharField(max_length=30)
    email = forms.EmailField()

class CategoriaForm(forms.Form):
    nombre = forms.CharField(max_length=30)

class PostForm(forms.Form):
    titulo = forms.CharField(max_length=50)
    contenido = forms.CharField(widget=forms.Textarea)
    fecha = forms.DateField()

class BuscaPostForm(forms.Form):
    titulo = forms.CharField(max_length=50)