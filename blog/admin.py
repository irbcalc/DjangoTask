from django.contrib import admin
from blog.models import Quote

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'source', 'weight', 'likes', 'dislikes', 'views', 'created_at')
    search_fields = ('text', 'source')
    list_filter = ('source', 'created_at')
    ordering = ('-likes',)


