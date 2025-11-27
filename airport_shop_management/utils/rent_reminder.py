import frappe

def send_rent_reminders():
    tenants = frappe.get_all("Tenant", fields=["name1", "email"])

    for t in tenants:
        if t.email:
            frappe.sendmail(
                recipients=t.email,
                subject="Monthly Rent Reminder",
                message=f"Dear {t.name1}, this is a reminder to pay your monthly rent."
            )
