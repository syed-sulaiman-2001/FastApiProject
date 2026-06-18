from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from database import session, engine
from models import Product
import database_models 
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind = engine)


@app.get("/")
def greet():
    return "Hello, World!"

products = [
    Product(id=1, name="Product A", description="Description A", price=10.99, quantity=10),
    Product(id=2, name="Product B", description="Description B", price=19.99, quantity=5),
    Product(id=3, name="Product C", description="Description C", price=5.99, quantity=20),
]

def get_data():
    db = session()
    try:
        yield db
    finally:        
        db.close()

def dbinit():
    db = session()
    count = db.query(database_models.Product).count()
    if count == 0:

        for product in products:
            db.add(database_models.Product(**product.model_dump()))
    db.commit()

dbinit()

@app.get("/products/")
def get_products(db: Session = Depends(get_data)):
    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_data)):
    db_product =  db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}


@app.post("/products/")
def create_product(product: Product, db: Session = Depends(get_data)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/products/{id}")
def update_product(id: int, updated_product: Product, db: Session = Depends(get_data)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        for key, value in updated_product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        return db_product
    return {"error": "Product not found"}


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_data)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted"}
    return {"error": "Product not found"}