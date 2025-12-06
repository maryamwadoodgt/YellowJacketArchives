from django.shortcuts import render
from django.utils.translation import gettext_lazy as _


def index(request):
    template_data = {}
    template_data['title'] = _('Yellow Jackets Archives')
    return render(request, 'home/index.html', {'template_data': template_data})


def about(request):
    template_data = {}
    template_data['title'] = _('About')
    return render(request, 'home/about.html', {'template_data': template_data})