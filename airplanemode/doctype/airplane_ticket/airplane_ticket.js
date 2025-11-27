frappe.ui.form.on('Airplane Ticket', {
    refresh: function(frm) {
        // Optional: Update page title
        if (frm.doc.name && frm.doc.source_airport_code && frm.doc.destination_airport_code) {
            let heading = `${frm.doc.name} (${frm.doc.source_airport_code} → ${frm.doc.destination_airport_code})`;
            frm.page.set_title(heading);
        }

        if (frm.doc.docstatus === 0) { // Only before submit (Draft)
            frm.add_custom_button(__('Assign Seat(s)'), function() {
                let d = new frappe.ui.Dialog({
                    title: 'Assign Seat(s)',
                    fields: [
                        {
                            label: 'Seat Number(s)',
                            fieldname: 'seat_numbers',
                            fieldtype: 'Small Text',
                            description: 'Enter one or more seats, separated by commas (e.g., 15C, 15D)',
                            reqd: 1
                        }
                    ],
                    primary_action_label: 'Assign',
                    primary_action(values) {
                        // This line is required by the assignment feedback!
                        frm.set_value('seat', values.seat_numbers);

                        // If you also need to call backend, keep this too:
                        frappe.call({
                            method: 'airplane_mode.airplane_mode.doctype.airplane_ticket.airplane_ticket.assign_seats',
                            args: {
                                ticket_name: frm.doc.name,
                                seat_numbers: values.seat_numbers
                            },
                            callback: function(r) {
                                if (!r.exc) {
                                    frm.reload_doc();
                                    frappe.msgprint(__('Seat(s) assigned successfully!'));
                                    d.hide();
                                }
                            }
                        });
                    }
                });

                // Optionally pre-fill existing seat(s)
                if (frm.doc.seat) {
                    d.set_value('seat_numbers', frm.doc.seat);
                }

                d.show();
            }, __('Actions'));
        }
    }
});