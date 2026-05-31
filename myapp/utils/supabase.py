from django.conf import settings
from supabase import create_client

supabase = create_client(settings.SUPABASE_PROJECT_URL, settings.SUPABASE_SECRET_KEY)
