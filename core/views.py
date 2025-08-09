"""
Simple Core App Views - Basic implementation to get started
"""
from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json


class HomeView(TemplateView):
    """Homepage view"""
    template_name = 'home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Mock data for now - replace with real data later
        context['featured_products'] = []
        context['featured_categories'] = [
            {'name': 'Engagement Rings', 'slug': 'engagement-rings', 'description': 'Beautiful engagement rings'},
            {'name': 'Necklaces', 'slug': 'necklaces', 'description': 'Elegant necklaces'},
            {'name': 'Earrings', 'slug': 'earrings', 'description': 'Stunning earrings'},
            {'name': 'Bracelets', 'slug': 'bracelets', 'description': 'Luxury bracelets'},
        ]
        
        return context


class AboutView(TemplateView):
    """About Us page"""
    template_name = 'core/about.html'


class ContactView(TemplateView):
    """Contact Us page"""
    template_name = 'core/contact.html'
    
    def post(self, request, *args, **kwargs):
        """Handle contact form submission"""
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if all([name, email, subject, message]):
            # For now, just show success message
            # Later, you can add email sending functionality
            messages.success(request, 'Thank you for your message! We\'ll get back to you soon.')
        else:
            messages.error(request, 'Please fill in all fields.')
        
        return self.get(request, *args, **kwargs)


class SearchView(TemplateView):
    """Search results page"""
    template_name = 'search/search_results.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        
        # Mock search results for now
        context['products'] = []
        context['recommended_products'] = []
        
        return context


@require_POST
@csrf_exempt
def newsletter_subscribe(request):
    """Handle newsletter subscription"""
    try:
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            email = data.get('email', '').strip()
        else:
            email = request.POST.get('email', '').strip()
        
        if not email:
            return JsonResponse({
                'success': False,
                'message': 'Email address is required.'
            })
        
        # Basic email validation
        if '@' not in email or '.' not in email:
            return JsonResponse({
                'success': False,
                'message': 'Please enter a valid email address.'
            })
        
        # For now, just return success
        # Later, you can save to database and send confirmation email
        return JsonResponse({
            'success': True,
            'message': 'Thank you for subscribing!'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'An error occurred. Please try again later.'
        })


# Simple static page views
class FAQView(TemplateView):
    template_name = 'core/faq.html'

class PrivacyPolicyView(TemplateView):
    template_name = 'core/privacy_policy.html'

class TermsOfServiceView(TemplateView):
    template_name = 'core/terms_of_service.html'

class ShippingView(TemplateView):
    template_name = 'core/shipping.html'

class ReturnsView(TemplateView):
    template_name = 'core/returns.html'

class SizeGuideView(TemplateView):
    template_name = 'core/size_guide.html'

class CareGuideView(TemplateView):
    template_name = 'core/care_guide.html'

class GiftCardsView(TemplateView):
    template_name = 'core/gift_cards.html'


# Custom error handlers (optional)
def custom_404(request, exception):
    """Custom 404 error page"""
    return render(request, 'errors/404.html', status=404)


def custom_500(request):
    """Custom 500 error page"""
    return render(request, 'errors/500.html', status=500)


# Context processor for global template variables
def global_context(request):
    """Add global context variables to all templates"""
    return {
        'current_year': 2025,
        'company_name': 'Loop',
        'company_email': 'info@Loop.com',
        'company_phone': '+1 (555) 123-4567',
        'cart_count': 0,  # Mock data for now
        'wishlist_count': 0,  # Mock data for now
    }