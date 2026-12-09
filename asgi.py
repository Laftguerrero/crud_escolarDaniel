"""
ASGI config for crud_escolarDANIEL project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud_escolarDANIEL.settings')

application = get_asgi_application()
