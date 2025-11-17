from django.contrib import admin
from .models import User

admin.site.register(User)
admin.site.site_header = "Gestion de conférence"
admin.site.site_title = "Gestion de conférence" 
admin.site.index_title = "Gestion de conférence scientifique"