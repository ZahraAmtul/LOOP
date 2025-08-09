"""
Simple Core App URL Configuration
"""
from django.urls import path
from . import views


urlpatterns = [
    # Homepage
    path('', views.HomeView.as_view(), name='home'),
    
    # Static Pages
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('faq/', views.FAQView.as_view(), name='faq'),
    
    # Search
    path('search/', views.SearchView.as_view(), name='search'),
    
    # Legal Pages
    path('privacy-policy/', views.PrivacyPolicyView.as_view(), name='privacy_policy'),
    path('terms-of-service/', views.TermsOfServiceView.as_view(), name='terms_of_service'),
    path('shipping/', views.ShippingView.as_view(), name='shipping'),
    path('returns/', views.ReturnsView.as_view(), name='returns'),
    
    # Guides
    path('size-guide/', views.SizeGuideView.as_view(), name='size_guide'),
    path('care-guide/', views.CareGuideView.as_view(), name='care_guide'),
    path('gift-cards/', views.GiftCardsView.as_view(), name='gift_cards'),
    
    # Newsletter
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
]