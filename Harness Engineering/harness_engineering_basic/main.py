# Entry point for the harness engineering basic module

from models import AgentRequest
from harness import AgentHarness

harness = AgentHarness(max_requests=5)

request = AgentRequest(order_id="po-1024", 
                       message="Find status for PO-1024"
                    )
response = harness.run(request)
print(response)