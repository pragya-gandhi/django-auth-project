from django.contrib import admin

# Register your models here.

from blogpanel.models import Category,Post

class AdminCategory(admin.ModelAdmin):
    list_display=('id','catname')

class Adminpost(admin.ModelAdmin):
    list_display=('id','title','content','datetime_post','category_name')

admin.site.register(Category,AdminCategory)
admin.site.register(Post,Adminpost)    
