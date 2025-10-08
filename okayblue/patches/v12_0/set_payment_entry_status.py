import mrinimitable


def execute():
	mrinimitable.reload_doctype("Payment Entry")
	mrinimitable.db.sql(
		"""update `tabPayment Entry` set status = CASE
		WHEN docstatus = 1 THEN 'Submitted'
		WHEN docstatus = 2 THEN 'Cancelled'
		ELSE 'Draft'
		END;"""
	)
