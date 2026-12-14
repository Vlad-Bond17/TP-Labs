from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
 
class Category(Base):
    __tablename__ ="categories"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan"
    )
 

class Product(Base):
    __tablename__ ="products"
 
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category",back_populates="products")