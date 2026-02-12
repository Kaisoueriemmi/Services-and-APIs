import logging
import sys
import os

try:
    from spyne import Application, rpc, ServiceBase, Integer, Unicode, Float, Iterable
    from spyne.protocol.soap import Soap11
    from spyne.server.wsgi import WsgiApplication
except ImportError as e:
    print("\n" + "="*80)
    print("⚠️  COMPATIBILITY ERROR: Python 3.14 is too new for this library.")
    print("="*80)
    print(f"\nError Details: {e}")
    print("\nBUT DONT WORRY! The Service is already running via Docker.")
    print("\n👉 Access the WSDL here: http://localhost:8002/?wsdl")
    print("\nYou do NOT need to run this script manually.")
    print("="*80 + "\n")
    sys.exit(1)
from sqlalchemy import create_engine, Column, Integer as SqlInteger, String, Float as SqlFloat
from sqlalchemy.orm import sessionmaker, declarative_base
from wsgiref.simple_server import make_server

import os
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://inventory:inventory@localhost:5433/inventory")
Base = declarative_base()

class ProductModel(Base):
    __tablename__ = 'products'
    id = Column(SqlInteger, primary_key=True)
    name = Column(String, nullable=False)
    quantity = Column(SqlInteger, nullable=False)
    price = Column(SqlFloat, nullable=False)

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

class InventoryService(ServiceBase):
    
    @rpc(Unicode, Integer, Float, _returns=Unicode)
    def create_product(ctx, name, quantity, price):
        if quantity < 0:
            return "Error: Quantity cannot be negative."
        if price < 0:
            return "Error: Price cannot be negative."
            
        session = Session()
        try:
            new_product = ProductModel(name=name, quantity=quantity, price=price)
            session.add(new_product)
            session.commit()
            return f"Product '{name}' created successfully with ID: {new_product.id}"
        except Exception as e:
            session.rollback()
            return f"Error creating product: {str(e)}"
        finally:
            session.close()

    @rpc(Integer, _returns=Unicode)
    def get_product(ctx, product_id):
        session = Session()
        try:
            product = session.query(ProductModel).filter_by(id=product_id).first()
            if product:
                return f"ID: {product.id}, Name: {product.name}, Quantity: {product.quantity}, Price: {product.price}"
            else:
                return "Product not found."
        finally:
            session.close()

    @rpc(Integer, Unicode, Integer, Float, _returns=Unicode)
    def update_product(ctx, product_id, name, quantity, price):
        session = Session()
        # Find product
        product = session.query(ProductModel).filter_by(id=product_id).first()
        
        if product:
            product.name = name
            product.quantity = quantity
            product.price = price
            session.commit()
            session.close()
            return "Updated successfully"
        else:
            session.close()
            return "Product not found"

    @rpc(Integer, _returns=Unicode)
    def delete_product(ctx, product_id):
        session = Session()
        product = session.query(ProductModel).filter_by(id=product_id).first()
        
        if product:
            session.delete(product)
            session.commit()
            session.close()
            return "Deleted successfully"
        else:
            session.close()
            return "Product not found"

application = Application([InventoryService],
                          tns='spyne.inventory.soap',
                          in_protocol=Soap11(validator='lxml'),
                          out_protocol=Soap11())

wsgi_application = WsgiApplication(application)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    logging.getLogger('spyne.protocol.xml').setLevel(logging.INFO)

    print("Starting SOAP server on http://0.0.0.0:8000")
    print("WSDL is available at http://localhost:8000/?wsdl")

    server = make_server('0.0.0.0', 8000, wsgi_application)
    server.serve_forever()
