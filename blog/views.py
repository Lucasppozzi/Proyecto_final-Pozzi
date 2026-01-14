from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post

# Vistas simples
def inicio(request):
    return render(request, "blog/inicio.html")

def about(request):
    return render(request, "blog/about.html")

# CBV para el modelo Post (Pages)
class PostList(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"

class PostDetail(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'fecha', 'imagen']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

class PostUpdate(LoginRequiredMixin, UpdateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'fecha', 'imagen']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post_list')

class PostDelete(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy('post_list')


from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import redirect

def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.cleaned_data.get('username')
            clave = form.cleaned_data.get('password')
            user = authenticate(username=usuario, password=clave)
            if user is not None:
                login(request, user)
                return redirect("inicio")
    form = AuthenticationForm()
    return render(request, "blog/login.html", {"form": form})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("inicio")
    form = UserCreationForm()
    return render(request, "blog/register.html", {"form": form})

def logout_request(request):
    logout(request)
    return redirect("inicio")

from django.contrib.auth.decorators import login_required

@login_required
def ver_perfil(request):
    return render(request, "blog/perfil.html")

from django.contrib.auth.decorators import login_required
from .models import Mensaje
from django.contrib.auth.models import User

@login_required
def bandeja_entrada(request):
    # Traemos los mensajes donde el usuario logueado es el receptor
    mensajes = Mensaje.objects.filter(receptor=request.user).order_by('-fecha')
    return render(request, "blog/bandeja.html", {"mensajes": mensajes})

@login_required
def enviar_mensaje(request):
    if request.method == "POST":
        receptor_id = request.POST.get("receptor")
        contenido = request.POST.get("cuerpo")
        receptor = User.objects.get(id=receptor_id)
        
        # Guardamos el mensaje usando el modelo que ya tienes en models.py
        Mensaje.objects.create(emisor=request.user, receptor=receptor, mensaje=contenido)
        return redirect("bandeja")
    
    # Lista de usuarios para elegir a quién enviarle el mensaje
    usuarios = User.objects.exclude(id=request.user.id)
    return render(request, "blog/enviar_mensaje.html", {"usuarios": usuarios})