from django.contrib import admin
from .models import Project,Resume,Portfolios, Post

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'start_date')
    list_filter = ('category',)
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')


admin.site.register(Resume)
admin.site.register(Portfolios)
admin.site.register(Post)
