from django.contrib import admin
from django.contrib.admin import AdminSite

class WallyraAdminSite(AdminSite):
    site_header = 'Wallyra Administration'
    site_title = 'Wallyra Admin'
    index_title = 'Welcome to Wallyra Admin Panel'

admin_site = WallyraAdminSite(name='wallyra_admin')
