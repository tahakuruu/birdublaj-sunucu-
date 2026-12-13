from fastapi import FastAPI

app = FastAPI(
    title="BiDublaj",
    description="BiDublaj sunucu altyapısı",
    version="1.0.0"
)

@app.get("/")
def ana_sayfa():
    return {
        "mesaj": "BiDublaj sunucusu çalışıyor!",
        "durum": "aktif"
    }

@app.get("/saglik")
def saglik():
    return {"durum": "sağlıklı"}
