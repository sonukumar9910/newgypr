import os
import sys
import django

# Add the project root directory to Python path
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gypr_internal_work.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth import authenticate

def check_admin():
    try:
        # Check if admin user exists
        admin_user = User.objects.get(username='Admin')
        print(f"Admin user exists: Yes")
        print(f"Is superuser: {admin_user.is_superuser}")
        
        # Test authentication
        user = authenticate(username='Admin', password='Admin@123')
        print(f"Authentication successful: {user is not None}")
        
        if user is None:
            print("Authentication failed - password might be incorrect")
        
    except User.DoesNotExist:
        print("Admin user does not exist")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    print(f"Project root: {project_root}")
    check_admin()