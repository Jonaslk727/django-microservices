class OrderRepository:
    def __init__(self):
        self.orders = []
        self.next_id = 1

    def get_all(self):
        return self.orders

    def get_by_id(self, order_id):
        for order in self.orders:
            if order["id"] == order_id:
                return order
        return None

    def create(self, product_id, product_name, quantity, unit_price, total_price, status="created"):
        order = {
            "id": self.next_id,
            "product_id": product_id,
            "product_name": product_name,
            "quantity": quantity,
            "unit_price": unit_price,
            "total_price": total_price,
            "status": status,
        }
        self.orders.append(order)
        self.next_id += 1
        return order

    def update(self, order_id, status=None):
        order = self.get_by_id(order_id)
        if order:
            if status is not None:
                order["status"] = status
            return order
        return None

    def delete(self, order_id):
        for i, order in enumerate(self.orders):
            if order["id"] == order_id:
                self.orders.pop(i)
                return True
        return False
