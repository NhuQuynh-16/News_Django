from django.db import models

class Subscriber(models.Model):
    name = models.CharField("Họ và tên", max_length=100)
    email = models.EmailField("Email")
    interest = models.CharField("Sở thích", max_length=20, choices=[
        ('thoi-su', 'Thời sự'),
        ('kinh-doanh', 'Kinh doanh'),
        ('cong-nghe', 'Công nghệ'),
        ('giai-tri', 'Giải trí'),
    ])
    
    def __str__(self):
        return self.name


