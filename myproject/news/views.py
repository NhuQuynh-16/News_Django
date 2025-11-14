from django.shortcuts import render, redirect
from .forms import SubscriberForm

def home(request):
    if request.method == 'POST':
        form = SubscriberForm(request.POST)
        if form.is_valid():
            form.save()  # Tự động lưu vào database
            return redirect('success')
    else:
        form = SubscriberForm()
    
    return render(request, 'news/home.html', {'form': form})

def success(request):
    return render(request, 'news/success.html')
