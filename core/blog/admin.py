from django.contrib import admin
from .models import Post, Category


class Postadmin(admin.ModelAdmin):
    list_display = ("author", "title", "status", "category", "published_date", "create_at", )


admin.site.register(Post, Postadmin)
admin.site.register(Category)