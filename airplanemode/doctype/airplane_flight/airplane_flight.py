import frappe
import datetime
from frappe.website.website_generator import WebsiteGenerator
from frappe.utils import nowdate, date_diff

class AirplaneFlight(WebsiteGenerator):

    def before_submit(self):
        #  Block submission unless status is Completed
        if self.status != "Completed":
            frappe.throw("You can only submit the flight if its status is 'Completed'.")

        #  Block submitting Scheduled flights that depart in < 24 hours
        if self.status == "Scheduled" and self.date_of_departure:
            days_diff = (
                (self.date_of_departure - nowdate()).days
                if isinstance(self.date_of_departure, datetime.date)
                else date_diff(self.date_of_departure, nowdate())
            )

            if days_diff <= 1:
                frappe.throw("You cannot submit this flight because it departs in less than 24 hours.")
