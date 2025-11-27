import frappe
from frappe.utils import now_datetime

def generate_monthly_rent():
    today = now_datetime()
    current_year = today.year
    current_month = today.month

    contracts = frappe.get_all(
        "Shop Contract",
        fields=["name", "shop", "tenant", "rent_amount", "start_date", "end_date"]
    )

    for c in contracts:
        exists = frappe.db.exists(
            "Rent Payment",
            {
                "shop_contract": c.name,
                "date_paid": ["between", (f"{current_year}-{current_month}-01", f"{current_year}-{current_month}-31")]
            }
        )

        if not exists:
            doc = frappe.new_doc("Rent Payment")
            doc.shop_contract = c.name
            doc.date_paid = today
            doc.amount = c.rent_amount
            doc.save(ignore_permissions=True)
