from django.db import models
from datetime import date


from django.db import models
from django.utils import timezone
from django.urls import reverse

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('programming', 'برنامه نویسی'),
        ('web_design', 'طراحی سایت'),
        ('graphic', 'طراحی گرافیک'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="نام پروژه")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name="دسته بندی")
    image = models.ImageField(upload_to='projects/', verbose_name="تصویر پروژه")
    description = models.TextField(verbose_name="توضیحات پروژه")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(verbose_name="تاریخ پایان")
    project_url = models.URLField(blank=True, verbose_name="لینک پروژه")
    slug = models.SlugField(max_length=200, unique=True, allow_unicode=True)
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'slug': self.slug})
    
    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"
# Create your models here.
class Resume(models.Model):
    title = models.CharField(max_length=50)
    expert = models.CharField(max_length=50)
    description= models.TextField()
    date = models.DateTimeField()

    def __str__(self):
        return self.title


class Portfolios(models.Model):
    title = models.CharField(max_length= 50)
    exerpt = models.CharField(max_length=50)
    body = models.TextField()
    # author = models.ForeignKey('accounts.CustomUser',on_delete= models.CASCADE)
    date = models.DateField(default =date.today)
    photo = models.ImageField(upload_to='posts/', default='posts/default.jpg')  # یا هر مقدار پیش‌فرض دیگر
    def __str__(self):
        return self.title
    
class Post(models.Model):
    title = models.CharField(max_length= 50)
    exerpt = models.CharField(max_length=50)
    body = models.TextField()
    # author = models.ForeignKey('accounts.CustomUser',on_delete= models.CASCADE)
    date = models.DateField(default =date.today)
    photo = models.ImageField(upload_to='posts/', default='posts/default.jpg')  # یا هر مقدار پیش‌فرض دیگر
    def __str__(self):
        return self.title