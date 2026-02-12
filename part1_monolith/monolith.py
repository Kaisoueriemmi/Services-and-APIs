import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QMessageBox, QHeaderView)
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://inventory:inventory@localhost:5433/inventory"
Base = declarative_base()

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)

try:
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    print("Connected to database successfully.")
except Exception as e:
    print("Error connecting to database:", repr(e))
    sys.exit(1)

class InventoryApp(QWidget):
    def __init__(self):
        super().__init__()
        self.session = Session()
        self.initUI()
        self.load_products()

    def initUI(self):
        self.setWindowTitle('Inventory Manager')
        self.setGeometry(100, 100, 600, 400)

        layout = QVBoxLayout()

        form_layout = QHBoxLayout()
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Name")

        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Quantity")

        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Price")

        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(QLabel("Qty:"))
        form_layout.addWidget(self.qty_input)
        form_layout.addWidget(QLabel("Price:"))
        form_layout.addWidget(self.price_input)

        layout.addLayout(form_layout)

        buttons_layout = QHBoxLayout()
        
        self.add_btn = QPushButton("Add")
        self.add_btn.clicked.connect(self.add_product)
        
        self.delete_btn = QPushButton("Delete")
        self.delete_btn.clicked.connect(self.delete_product)

        buttons_layout.addWidget(self.add_btn)
        buttons_layout.addWidget(self.delete_btn)

        layout.addLayout(buttons_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Qty", "Price"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def load_products(self):
        self.table.setRowCount(0)
        products = self.session.query(Product).all()
        
        for row, product in enumerate(products):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(str(product.id)))
            self.table.setItem(row, 1, QTableWidgetItem(product.name))
            self.table.setItem(row, 2, QTableWidgetItem(str(product.quantity)))
            self.table.setItem(row, 3, QTableWidgetItem(str(product.price)))

    def add_product(self):
        name = self.name_input.text()
        qty_text = self.qty_input.text()
        price_text = self.price_input.text()

        if not name or not qty_text or not price_text:
            QMessageBox.warning(self, "Error", "Please fill all fields")
            return

        try:
            qty = int(qty_text)
            price = float(price_text)

            if qty < 0 or price < 0:
                QMessageBox.warning(self, "Error", "Values must be positive")
                return

            new_product = Product(name=name, quantity=qty, price=price)
            self.session.add(new_product)
            self.session.commit()
            
            self.load_products()
            
            # Clear inputs
            self.name_input.clear()
            self.qty_input.clear()
            self.price_input.clear()
            
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid numbers")
        except Exception as e:
            self.session.rollback()
            print("Error adding product:", e)

    def delete_product(self):
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Error", "Select a row to delete")
            return

        product_id = int(self.table.item(current_row, 0).text())
        
        product = self.session.query(Product).filter_by(id=product_id).first()
        if product:
            self.session.delete(product)
            self.session.commit()
            self.load_products()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = InventoryApp()
    window.show()
    sys.exit(app.exec_())
