import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "pos_closing_entry")

	mrinimitable.db.sql("update `tabPOS Closing Entry` set `status` = 'Failed' where `status` = 'Queued'")
