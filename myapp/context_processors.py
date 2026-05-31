from django.conf import settings
import os


def supabase_settings(request):
    return {
        "SUPABASE_PROJECT_REF": os.getenv("SUPABASE_PROJECT_REF"),
        "SUPABASE_BUCKET": os.getenv("SUPABASE_BUCKET"),
    }
