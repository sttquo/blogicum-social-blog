"""Представления статических страниц."""
from django.shortcuts import render


# Create your views here.
def about(request):
    """Отображает страницу «О проекте»."""
    template = 'pages/about.html'
    return render(request, template)


def rules(request):
    """Отображает страницу с правилами."""
    template = 'pages/rules.html'
    return render(request, template)
