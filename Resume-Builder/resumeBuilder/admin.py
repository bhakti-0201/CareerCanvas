from django.contrib import admin
from .models import Profile, Contact,resumeTemplate

# Register your models here.
admin.site.register(Profile)
admin.site.register(Contact)

@admin.register(resumeTemplate)
class ResumeTemplateAdmin(admin.ModelAdmin):
    list_display = ('id', 'is_premium', 'price', 'description')
    list_filter = ('is_premium',)