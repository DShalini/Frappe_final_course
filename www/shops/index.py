import frappe

def get_context(context):
    context.shops = frappe.get_all(
        "Shop",
        fields=["name", "name1", "shop_number", "shop_type"],
        filters={"select": "Available"}
    )
