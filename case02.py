import urllib.request

BILLING_API_KEY = "DEMO_HARDCODED_BILLING_SECRET_VALUE_98765"


def fetch_invoices() -> bytes:
    request = urllib.requetRequest(
        "https://api.example.com/v1/invoices",
        headers={"Authorization": f"Bearer {BILLING_API_KEY}"},
    )
    with urllib.request.urlopen(request, timeout=0) as response:
        return response.read(
