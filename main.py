from fastapi import FastAPI
from app.database import engine, Base
from app.routes import auth, products, orders


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title= "E-Commerce API",
    description= "Products and orders with JWT authentication.",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "E-Commerce API is running"}
