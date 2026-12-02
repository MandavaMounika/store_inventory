from sqlalchemy import Column, Integer, String, Numeric, CheckConstraint
from app.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)  
    name = Column(String, nullable=False, index=True)
    description = Column(String)    
    price = Column(Numeric(10, 2), nullable=False, index=True) 
    quantity = Column(Integer, nullable=False, index=True)  
    category = Column(String, nullable=False, index=True)   
    __table_args__ = (
        CheckConstraint('price >= 0', name='check_price_non_negative'),
        CheckConstraint('quantity >= 0', name='check_quantity_non_negative')
    )