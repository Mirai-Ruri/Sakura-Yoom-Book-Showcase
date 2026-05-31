from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.models import User, Group

from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm
from unfold.admin import ModelAdmin

from .models import BookModel
from myapp import models

import logging
import os
from django.conf import settings
from supabase import create_client
from .models import BookModel

logger = logging.getLogger(__name__)
supabase = create_client(settings.SUPABASE_PROJECT_URL, settings.SUPABASE_SECRET_KEY)


# admin.site.register(BookModel)

admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    # Forms loaded from `unfold.forms`
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


@admin.register(BookModel)
class BookAdmin(ModelAdmin):
    
    def save_model(self, request, obj, form, change):

        uploaded_file = form.cleaned_data.get("image")

        # Save first so primary key exists
        if obj.pk is None:
            super().save_model(request, obj, form, change)

        if uploaded_file:

            original_name = os.path.basename(uploaded_file.name)

            # Example:
            # posts/1/photo.png
            supabase_path = f"posts/{obj.pk}/{original_name}"

            # Read uploaded file directly
            file_content = uploaded_file.read()

            # Upload to Supabase Storage
            try:
                supabase.storage.from_(settings.SUPABASE_BUCKET).upload(
                    supabase_path,
                    file_content,
                    {
                        "content-type": uploaded_file.content_type,
                        "x-upsert": "true",
                    },
                )
            except Exception as exc:
                logger.exception("Supabase upload failed for %s", supabase_path)
                raise

            # Save storage path
            obj.image_supabase = supabase_path

            # Remove local Django image
            if obj.image:
                obj.image.delete(save=False)

            obj.image = None

        super().save_model(request, obj, form, change)
