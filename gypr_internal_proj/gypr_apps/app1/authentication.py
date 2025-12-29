import logging
from rest_framework.exceptions import AuthenticationFailed
from .models import CustomToken, ConsultancyUser
from rest_framework.authentication import BaseAuthentication

# Setup logger
logger = logging.getLogger(__name__)

from rest_framework.permissions import BasePermission

class IsConsultancyUserAuthenticated(BasePermission):
    def has_permission(self, request, view):
        # Check if consultancy_user is set (i.e., the user is authenticated)
        return hasattr(request, '_user') and request._user is not None

class IsConsultancyUserAdmin(BasePermission):
    """
    Custom permission to check if the consultancy user is an admin.
    """
    def has_permission(self, request, view):
        # Check if consultancy_user is authenticated and has the 'is_admin' attribute set to True
        if hasattr(request, '_user'):
            return request._user.role == 'admin_user'  # Assuming 'is_admin' is a boolean attribute of ConsultancyUser
        return False

class ConsultancyTokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        # Get token from the header
        token = request.headers.get('Authorization')

        if not token:
            logger.error("No token provided.")
            raise AuthenticationFailed("No token provided.")
        
        try:
            # Extract the token value (assuming "Token <token>" format)
            token = token.split()[1]  # This splits "Token <your_token>" into token
        except IndexError:
            logger.error("Invalid token format. Expected 'Token <token>'.")
            raise AuthenticationFailed("Invalid token format. Expected 'Token <token>'.")

        try:
            # Check if the token exists in the CustomToken table
            custom_token = CustomToken.objects.get(token=token)
            # Fetch the related ConsultancyUser
            consultancy_user = custom_token.user  # Assuming foreign key is named 'user'
            
            return (consultancy_user, token)  # Return the user and the token
        except CustomToken.DoesNotExist:
            logger.error(f"Invalid token: {token} does not exist in CustomToken table.")
            raise AuthenticationFailed("Invalid token.")
        except Exception as e:
            logger.error(f"Unexpected error in authentication: {e}")
            raise AuthenticationFailed(f"Unexpected error: {e}")
