class InvoiceStore:
    def __init__(self):
        self._by_order = {}

    def find(self, order_id):
        return self._by_order.get(order_id)

    def insert(self, invoice):
        self._by_order[invoice["order_id"]] = invoice
        return invoice
