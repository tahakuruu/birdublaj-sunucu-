
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(
    title="BiDublaj",
    description="BiDublaj sunucu altyapısı",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "index.html"

@app.get("/")
def ana_sayfa():
    if not HTML_FILE.exists():
        return {"hata": "index.html dosyası bulunamadı"}
    return FileResponse(HTML_FILE)

@app.get("/saglik")
def saglik():
    return {"durum": "sağlıklı"}
