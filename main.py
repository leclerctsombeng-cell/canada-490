from fastapi import FastAPI

app = FastAPI(title="Canada 490 API")

@app.get ("/health")
def health():
    return {"status": "READY", "day": 0, "target": "Shopify 2027"}