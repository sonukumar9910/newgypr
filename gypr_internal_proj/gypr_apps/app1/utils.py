from .models import CustomToken
from rest_framework.exceptions import ValidationError
def verify_token(token):
    try:
        custom_token = CustomToken.objects.get(token=token)
        if custom_token.is_valid():
            return custom_token.user
        else:
            raise ValidationError("Token has expired.")
    except CustomToken.DoesNotExist:
        raise ValidationError("Invalid token.")
    except Exception as e:
        print(f"Error during token verification: {e}")
        raise e
