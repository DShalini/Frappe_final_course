import frappe

def execute():
    tickets = frappe.get_all("Airplane Ticket", fields=["name", "seat"])
    
    for ticket in tickets:
        
        if ticket.seat:
            continue

        
        add_ons_count = frappe.db.count("Airplane Ticket Add On Item",
                                        {"parent": ticket.name})

       
        seat_number = add_ons_count + 1

       
        frappe.db.set_value("Airplane Ticket", ticket.name, "seat", f"{seat_number}A")

    frappe.db.commit()
