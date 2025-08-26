from django.contrib import admin
from home.models import Contact

# Register your models here.
# maemigrations means make changes and store it in a file
#migrate means apply the changes to the database
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'email', 'subject', 'date_created', 'is_read']
    list_filter = ['is_read', 'date_created']
    search_fields = ['first_name', 'last_name', 'email', 'subject']
    readonly_fields = ['date_created']
    list_editable = ['is_read']
    ordering = ['-date_created']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Message Details', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'date_created')
        }),
    )
    
    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'
    get_full_name.admin_order_field = 'first_name'