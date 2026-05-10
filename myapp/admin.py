from django.contrib import admin
from .models import Post, Comment, Contact, LoginDetail
# Register your models here.

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Contact)
admin.site.register(LoginDetail)



admin.site.site_header = 'BLOGSPOT | ADMIN PANEL'
admin.site.site_title = 'BLOGSPOT | BLOGGING WEBSITE'
admin.site.index_title= 'BlogSpot Site Administration'
