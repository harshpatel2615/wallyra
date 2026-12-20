from django.utils import timezone
from coreapp.models import WebsiteVisit


class WebsiteVisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Track website visit
        if request.path.startswith('/admin/'):
            # Skip admin pages
            response = self.get_response(request)
            return response
        
        # Get session key
        if not request.session.session_key:
            request.session.create()
        
        # Create visit record (limit to avoid database spam)
        visit_key = f'visited_{request.path}'
        if visit_key not in request.session:
            WebsiteVisit.objects.create(
                session_id=request.session.session_key,
                page_url=request.path,
                page_title=request.path,  # Will be updated by view if needed
                ip_address=self.get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
            )
            request.session[visit_key] = True
        
        response = self.get_response(request)
        return response
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
