from django.contrib import admin

# Register your models here.
from sliderpanel.models import SliderPanel
class AdminSlider(admin.ModelAdmin):
    list_display=('slider_title','slider_img','slider_desc')
admin.site.register(SliderPanel,AdminSlider)
