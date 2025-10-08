import mrinimitable


def execute():
	if not mrinimitable.db.get_single_value("POS Settings", "invoice_type"):
		mrinimitable.db.set_single_value("POS Settings", "invoice_type", "POS Invoice")
