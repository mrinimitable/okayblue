import mrinimitable


def execute():
	"""
	Fetch and Set is_return & return_against from POS Invoice in POS Invoice References table.
	"""

	POSClosingEntry = mrinimitable.qb.DocType("POS Closing Entry")
	open_pos_closing_entries = (
		mrinimitable.qb.from_(POSClosingEntry)
		.select(POSClosingEntry.name)
		.where(POSClosingEntry.docstatus == 0)
		.run(pluck=True)
	)

	if not open_pos_closing_entries:
		return

	POSInvoiceReference = mrinimitable.qb.DocType("POS Invoice Reference")
	POSInvoice = mrinimitable.qb.DocType("POS Invoice")
	pos_invoice_references = (
		mrinimitable.qb.from_(POSInvoiceReference)
		.join(POSInvoice)
		.on(POSInvoiceReference.pos_invoice == POSInvoice.name)
		.select(POSInvoiceReference.name, POSInvoice.is_return, POSInvoice.return_against)
		.where(POSInvoiceReference.parent.isin(open_pos_closing_entries))
		.run(as_dict=True)
	)

	for row in pos_invoice_references:
		mrinimitable.db.set_value("POS Invoice Reference", row.name, "is_return", row.is_return)
		if row.is_return:
			mrinimitable.db.set_value("POS Invoice Reference", row.name, "return_against", row.return_against)
		else:
			mrinimitable.db.set_value("POS Invoice Reference", row.name, "return_against", None)
