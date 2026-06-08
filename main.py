from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, Session, relationship
from fastapi import HTTPException

# DATABASE CONFIG
DATABASE_URL = "postgresql://postgres:postgres123@database-1.cxmmayqqy861.eu-north-1.rds.amazonaws.com:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# MODELS
class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    contact_info= Column(String, nullable=False)

    products = relationship("Product", back_populates="supplier")

class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)

    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"))
    category_id = Column(Integer, ForeignKey("categories.category_id"))

    supplier = relationship("Supplier", back_populates="products")
    category = relationship("Category", back_populates="products")


# FASTAPI APP
app = FastAPI()

# DB SESSION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ROOT
@app.get("/")
def home():
    return {"message": "Inventory API Running"}

# SUPPLIERS
@app.post("/suppliers")
def create_supplier(name: str, contact: str, db: Session = Depends(get_db)):
    supplier = Supplier(name=name, contact_info=contact)
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    return supplier

@app.get("/suppliers")
def get_suppliers(db: Session = Depends(get_db)):
    return db.query(Supplier).all()

# CATEGORIES
@app.post("/categories")
def create_category(category_name: str, db: Session = Depends(get_db)):
    category = Category(name=category_name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@app.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

# PRODUCTS
@app.post("/products")
def create_product(
    name: str,
    price: float,
    quantity: int,
    supplier_id: int,
    category_id: int,
    db: Session = Depends(get_db)
):
    product = Product(
        name=name,
        price=price,
        quantity=quantity,
        supplier_id=supplier_id,
        category_id=category_id
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@app.get("/suppliers/{supplier_id}")
def get_supplier(supplier_id: int, db: Session = Depends(get_db)):
    supplier = db.query(Supplier).filter(Supplier.supplier_id == supplier_id).first()
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier

@app.get("/categories/{category_id}")
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.category_id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.product_id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
	
