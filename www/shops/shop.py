import frappe

def get_context(context):
    name = frappe.form_dict.get("name")
    context.shop = frappe.get_doc("Shop", name)
