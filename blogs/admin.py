from django.contrib import admin
from .models import Blog
# Register your models here.
class AdminModel(admin.ModelAdmin):
    list_display = ('title','created_at')
admin.site.register(Blog,AdminModel)