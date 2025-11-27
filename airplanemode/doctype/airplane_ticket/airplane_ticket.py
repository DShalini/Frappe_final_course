import frappe
import random
from frappe.model.document import Document

class AirplaneTicket(Document):

    def before_insert(self):
        # Auto-assign seat if empty
        if not self.seat:
            number = random.randint(1, 99)
            letter = random.choice(["A", "B", "C", "D", "E"])
            self.seat = f"{number}{letter}"

    def validate(self):
        self.remove_duplicate_addons()
        self.calculate_total_amount()

    def before_submit(self):
        # Ticket can only be submitted if status = "Boarded"
        if self.status != "Boarded":
            frappe.throw("You can only submit the Airplane Ticket when the status is 'Boarded'.")

    def remove_duplicate_addons(self):
        unique_addons = []
        seen_items = set()

        for d in (self.add_ons or []):
            if d.item not in seen_items:
                unique_addons.append(d)
                seen_items.add(d.item)

        self.add_ons = unique_addons

    def calculate_total_amount(self):
        # Convert flight_price safely to float
        try:
            flight_price = float(self.flight_price) if self.flight_price else 0
        except:
            flight_price = 0

        # Convert addon amounts safely to float
        addons_total = 0
        for d in (self.add_ons or []):
            try:
                addons_total += float(d.amount) if d.amount else 0
            except:
                addons_total += 0

        # Final total
        self.total_amount = flight_price + addons_total
