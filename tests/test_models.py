import os
import logging
import unittest
from service.models import Product, Category, db
from service import app
from tests.factories import ProductFactory

DATABASE_URI = os.getenv(
    "DATABASE_URI", "postgresql://postgres:postgres@localhost:5432/postgres"
)


######################################################################
#  P R O D U C T   M O D E L   T E S T   C A S E S
######################################################################
class TestProductModel(unittest.TestCase):
    """Test Cases untuk Model Product"""

    @classmethod
    def setUpClass(cls):
        """Dijalankan sekali sebelum seluruh suite tes"""
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
        app.logger.setLevel(logging.CRITICAL)
        Product.init_db(app)

    @classmethod
    def tearDownClass(cls):
        """Dijalankan sekali setelah seluruh suite tes"""
        db.session.close()

    def setUp(self):
        """Dijalankan sebelum setiap tes individu"""
        db.session.query(Product).delete()
        db.session.commit()

    def tearDown(self):
        """Dijalankan setelah setiap tes individu"""
        db.session.remove()

    def test_create_a_product(self):
        """Memastikan produk dapat dibuat"""
        product = Product(name="Fedora", description="A red hat", price=12.50, available=True, category=Category.CLOTHS)
        self.assertEqual(str(product), "<Product Fedora id=[None]>")
        self.assertEqual(product.name, "Fedora")

    def test_read_a_product(self):
        """Memastikan fungsi Read bekerja"""
        product = ProductFactory()
        product.id = None
        product.create()
        found_product = Product.find(product.id)
        self.assertEqual(found_product.id, product.id)

    def test_update_a_product(self):
        """Memastikan fungsi Update bekerja"""
        product = ProductFactory()
        product.create()
        product.description = "testing"
        original_id = product.id
        product.update()
        self.assertEqual(product.id, original_id)
        self.assertEqual(product.description, "testing")

    def test_delete_a_product(self):
        """Memastikan fungsi Delete bekerja"""
        product = ProductFactory()
        product.create()
        self.assertEqual(len(Product.all()), 1)
        product.delete()
        self.assertEqual(len(Product.all()), 0)

    def test_list_all_products(self):
        """Memastikan fungsi List All bekerja"""
        for _ in range(5):
            ProductFactory().create()
        self.assertEqual(len(Product.all()), 5)

    def test_find_by_name(self):
        """Memastikan pencarian berdasarkan Nama berfungsi"""
        products = ProductFactory.create_batch(5)
        for product in products:
            product.create()
        name = products[0].name
        count = len([p for p in products if p.name == name])
        found = Product.find_by_name(name)
        self.assertEqual(found.count(), count)

    def test_find_by_availability(self):
        """Memastikan pencarian berdasarkan Ketersediaan berfungsi"""
        products = ProductFactory.create_batch(10)
        for product in products:
            product.create()
        available = products[0].available
        count = len([p for p in products if p.available == available])
        found = Product.find_by_availability(available)
        self.assertEqual(found.count(), count)

    def test_find_by_category(self):
        """Memastikan pencarian berdasarkan Kategori berfungsi"""
        products = ProductFactory.create_batch(10)
        for product in products:
            product.create()
        category = products[0].category
        count = len([p for p in products if p.category == category])
        found = Product.find_by_category(category)
        self.assertEqual(found.count(), count)