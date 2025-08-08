
from django.shortcuts import render
from .forms import Formtask
from.models import Task



# Create your views here.
def index(request):
    if request.method == 'POST':
        form = Formtask(request.POST)
        if form.is_valid():
            form.save()
            
    else:
        form = Formtask()

    tasks = Task.objects.all()  
    return render(request, 'index.html', {'form': form, 'taches': tasks})

   