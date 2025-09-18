
from django.contrib import admin
from .models import Job, Category

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'job_type', 'category', 'post_date')
    list_filter = ('job_type', 'category', 'location')
    search_fields = ('title', 'company', 'description')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields = ('name',)
