# Enterprise tools implementation

from models import PurchaseOrder

# Database is just an in-memory representation of purchase orders
# In a real enterprise implementation, 
# this function could call a REST API or an approved database service
Database = {
    "PO-1024":
    {
        "order_id":"PO-1024",
        "status": "pending",
        "supplier": "Supplier A",
        "amount": 1000
    }
}

def get_purchase_order(po_id: str) -> PurchaseOrder:
    po_data = Database.get(po_id.upper())
    if po_data:
        return PurchaseOrder(**po_data)
    return None