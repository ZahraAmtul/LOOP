"""
Loop Main URL Configuration - Simple version to get started
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Core app (homepage, about, contact, search, etc.)
    path('', include('core.urls')),
    
    # Future apps - uncomment as you create them:
    # path('products/', include('products.urls')),
    # path('collections/', include('categories.urls')),
    # path('cart/', include('cart.urls')),
    # path('orders/', include('orders.urls')),
    # path('account/', include('users.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "Loop Administration"
admin.site.site_title = "Loop Admin"
admin.site.index_title = "Welcome to Loop Administration"