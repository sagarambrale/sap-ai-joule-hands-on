
import hashlib
import json


class IdempotencyTool:

    def __init__(self):
        self.processed_requests = {}

    def generate_key(self, invoice_id, vendor_id, amount):

        request_data = {
            "invoice_id": invoice_id,
            "vendor_id": vendor_id,
            "amount": amount
        }

        request_string = json.dumps(
            request_data,
            sort_keys=True
        )

        return hashlib.sha256(
            request_string.encode()
        ).hexdigest()

    def process_invoice(self, invoice):

        key = self.generate_key(
            invoice["invoice_id"],
            invoice["vendor_id"],
            invoice["amount"]
        )

        # Check whether this request was already processed
        if key in self.processed_requests:

            print("DUPLICATE REQUEST DETECTED!")

            return {
                "status": "DUPLICATE",
                "message": "Invoice already processed",
                "result": self.processed_requests[key]
            }

        # Simulate SAP invoice creation
        sap_result = {
            "sap_document": "SAP-" + invoice["invoice_id"],
            "status": "CREATED"
        }

        # Store successful result
        self.processed_requests[key] = sap_result

        print("Invoice processed successfully!")

        return {
            "status": "SUCCESS",
            "result": sap_result
        }


if __name__ == "__main__":

    tool = IdempotencyTool()

    invoice = {
        "invoice_id": "INV-1001",
        "vendor_id": "ABC",
        "amount": 50000
    }

    print("\nFirst Request:")
    print(tool.process_invoice(invoice))

    print("\nSecond Request:")
    print(tool.process_invoice(invoice))

    print("\nThird Request:")
    print(tool.process_invoice(invoice))