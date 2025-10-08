import mrinimitable


def execute():
	# Update the reference_name, reference_doctype fields for Serial No where it is null

	sabb = mrinimitable.qb.DocType("Serial and Batch Bundle")
	sabb_entry = mrinimitable.qb.DocType("Serial and Batch Entry")
	serial_no = mrinimitable.qb.DocType("Serial No").as_("sn")

	query = (
		mrinimitable.qb.update(serial_no)
		.join(sabb_entry)
		.on(sabb_entry.serial_no == serial_no.name)
		.join(sabb)
		.on(sabb.name == sabb_entry.parent)
		.set(serial_no.reference_name, serial_no.purchase_document_no)
		.set(serial_no.reference_doctype, sabb.voucher_type)
		.set(serial_no.posting_date, sabb.posting_datetime)
		.where(
			(sabb.voucher_no == serial_no.purchase_document_no)
			& (sabb.is_cancelled == 0)
			& (sabb_entry.docstatus == 1)
		)
	)

	query.run()
