class ProductRepository:
    def __init__(self):
        self.products = [
            {
                "id": 1,
                "name": "Gaming Mouse",
                "price": 299.99,
            },
            {
                "id": 2,
                "name": "Mechanical Keyboard",
                "price": 799.99,
            },
            {
                "id": 3,
                "name": "Gaming Headset",
                "price": 499.99,
            },
        ]
        self.next_id = 4

    def get_all(self):
        return self.products

    def get_by_id(self, product_id):
        for product in self.products:
            if product["id"] == product_id:
                return product
        return None

    def create(self, name, price):
        product = {
            "id": self.next_id,
            "name": name,
            "price": price,
        }
        self.products.append(product)
        self.next_id += 1
        return product

    def update(self, product_id, name=None, price=None):
        product = self.get_by_id(product_id)
        if product:
            if name is not None:
                product["name"] = name
            if price is not None:
                product["price"] = price
            return product
        return None

    def delete(self, product_id):
        for i, product in enumerate(self.products):
            if product["id"] == product_id:
                self.products.pop(i)
                return True
        return False
