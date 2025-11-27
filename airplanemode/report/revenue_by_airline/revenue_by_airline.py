import frappe

def execute(filters=None):
    columns = [
        {
            "fieldname": "airline",
            "label": "Airline",
            "fieldtype": "Link",
            "options": "Airline"
        },
        {
            "fieldname": "total_revenue",
            "label": "Total Revenue",
            "fieldtype": "Currency",
        }
    ]

    data = frappe.db.sql("""
        SELECT 
            a.airline AS airline,
            SUM(t.total_amount) AS total_revenue
        FROM `tabAirplane Ticket` t
        JOIN `tabAirplane Flight` f ON t.flight = f.name
        JOIN `tabAirplane` a ON f.airplane = a.name
        WHERE t.docstatus = 1
        GROUP BY a.airline
    """, as_dict=True)

    
    total_revenue = sum(row.total_revenue for row in data)

    chart = {
        "data": {
            "labels": [row.airline for row in data],
            "datasets": [
                {
                    "name": "Total Revenue",
                    "values": [row.total_revenue for row in data]
                }
            ]
        },
        "type": "donut",
    }

    report_summary = [
        {
            "value": total_revenue,
            "indicator": "Light Green",
            "label": "Total Revenue",
            "datatype": "Currency",
        }
    ]

    return columns, data, "Here is the revenue by airline report", chart, report_summary
