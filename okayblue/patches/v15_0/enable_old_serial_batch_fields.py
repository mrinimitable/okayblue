import mrinimitable


def execute():
	sabb = mrinimitable.get_all("Serial and Batch Bundle", filters={"docstatus": ("<", 2)}, limit=1)
	if not sabb:
		mrinimitable.db.set_single_value("Stock Settings", "use_serial_batch_fields", 1)
