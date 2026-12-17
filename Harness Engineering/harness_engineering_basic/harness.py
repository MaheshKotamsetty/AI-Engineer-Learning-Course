#Execution Control for the harness engineering basic module

#from urllib import request

from tools import get_purchase_order
from models import AgentRequest

class AgentHarness:
    def __init__(self, max_requests = 5):
        self.max_requests = max_requests

    def run(self, request: AgentRequest):

        step_count = 0

        #step 1: Validate the request
        if not request.order_id:
            return "Purchase order ID is required"
        step_count += 1

        if step_count >= self.max_requests:
            return "Maximum number of steps reached"

        if not request.message.strip():
            return "Message is Empty"
        step_count += 1

        if step_count >= self.max_requests:
            return "Maximum number of steps reached"

        #step 2: simple intent routing
        message = request.message.upper()
        if "PO-1024" not in message:
            return "please provide a valid PO number"
        step_count += 1

        if step_count >= self.max_requests:
            return "Maximum number of steps reached"
        

        #step 3: execute the tool
        po = get_purchase_order(request.order_id)

        #step 4: validate tool result
        if not po:
            return "Purchase order not found"
        step_count += 1

        if step_count >= self.max_requests:
            return "Maximum number of steps reached"

        #step 5: return the response
        return (
            f"Purchase order {po.order_id}\n"
            f"Status: {po.status}\n"
            f"Supplier: {po.supplier}\n"
            f"Amount: {po.amount}"
        )