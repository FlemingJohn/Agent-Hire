from io import BytesIO

from fastapi import UploadFile
from pypdf import PdfReader


async def read_brief_file(upload: UploadFile) -> str:
    content = await upload.read()
    if (upload.filename or "").casefold().endswith(".pdf"):
        return "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(content)).pages).strip()
    return content.decode("utf-8", errors="replace").strip()
