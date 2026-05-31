import uuid
from myapp.utils.supabase import supabase
import os

BUCKET = os.getenv("SUPABASE_BUCKET")

def upload_image(file):
    file_ext = file.name.split(".")[-1]
    file_name = f"{uuid.uuid4()}.{file_ext}"

    file_bytes = file.read()

    res = supabase.storage.from_(BUCKET).upload(
        file_name,
        file_bytes,
        {
            "content-type": file.content_type,
            "x-upsert": "false",
        },
    )

    return file_name