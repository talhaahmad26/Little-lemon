from django.shortcuts import render
from .forms import BookingForm
from .models import Menu



# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form':form}
    return render(request, 'book.html', context)

def menu(request):
    menu_data = Menu.objects.all()
    return render(request,'menu.html',{'menu':menu_data})

def display_items(request,pk=None):
    if pk:
        items = Menu.objects.get(pk=pk)
    else:
        items = ''
    return render(request,'item.html',{'items':items})    