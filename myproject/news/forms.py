from django import forms
from .models import Subscriber

class SubscriberForm(forms.ModelForm):
    class Meta:
        model = Subscriber
        fields = '__all__'  # Django tự động tạo form từ model
        labels = {
            'name': 'Họ và tên',
            'email': 'Email', 
            'interest': 'Sở thích tin tức'
        }