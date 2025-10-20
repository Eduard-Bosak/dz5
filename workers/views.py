from django.shortcuts import render
from .models import Person
from django.http import HttpResponse
from django.template.loader import render_to_string
from workers.models import Person
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .models import Person


def home(request):
    template_name = 'HomeWork/index.html'
    a = {'home': Person.objects.values_list('name', 'skills')}
    return render(request, template_name, a)
def list(request):
    template_name = 'HomeWork/personal.html'
    b = {'all': Person.objects.values_list('name', 'sex', 'skills', 'skill_level', 'description', 'employment', 'gallery')}
    return render(request, template_name, b)
@login_required
def detail(request, pk):
    template_name = 'HomeWork/detail.html'
    c = {'detail': Person.objects.get(pk=pk)}
    return render(request, template_name, c)



