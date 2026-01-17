from django.contrib import admin
from .models import Post

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date') # <-- Столбцы, которые мы хотим видеть

admin.site.register(Post, PostAdmin)