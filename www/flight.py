import frappe

def get_context(context):
    name = frappe.form_dict.get("name")
    if not name:
        frappe.throw("Flight name is required", frappe.ValidationError)
    
    try:
        context.flight = frappe.get_doc("Airplane Flight", name)
        context.title = f"Flight {context.flight.name}"
    except frappe.DoesNotExistError:
        frappe.throw("Flight not found", frappe.NotFoundError)

