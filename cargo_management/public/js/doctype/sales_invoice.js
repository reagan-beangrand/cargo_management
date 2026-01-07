frappe.ui.form.on("Sales Invoice", {

	refresh(frm) {

		// Show Message on Advances
		(frm.doc.advances || []).forEach((adv) => {

			frm.layout.show_message(`
				<div>
					Credit: <a href="/app/payment-entry/${adv.reference_name}">${adv.reference_name}</a> <br/>
					Unallocated amount: <b>${frappe.format(adv.advance_amount, {fieldtype: "Currency"}, {only_value: true})}</b> <br/>
					<br/>
					Assigned to this invoice: <b>${frappe.format(adv.allocated_amount, {fieldtype: "Currency"}, {only_value: true})}</b>
				</div>`, 'blue', true
			);

		});

	},

});
