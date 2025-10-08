import mrinimitable


def execute():
	pos_invoice_merge_logs = mrinimitable.db.get_all(
		"POS Invoice Merge Log", {"docstatus": 1}, ["name", "pos_closing_entry"]
	)

	mrinimitable.db.auto_commit_on_many_writes = 1
	for log in pos_invoice_merge_logs:
		if log.pos_closing_entry and mrinimitable.db.exists("POS Closing Entry", log.pos_closing_entry):
			company = mrinimitable.db.get_value("POS Closing Entry", log.pos_closing_entry, "company")
			mrinimitable.db.set_value("POS Invoice Merge Log", log.name, "company", company)

	mrinimitable.db.auto_commit_on_many_writes = 0
