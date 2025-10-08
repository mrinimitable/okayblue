import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "bank", force=1)

	if (
		mrinimitable.db.table_exists("Bank")
		and mrinimitable.db.table_exists("Bank Account")
		and mrinimitable.db.has_column("Bank Account", "swift_number")
	):
		try:
			mrinimitable.db.sql(
				"""
				UPDATE `tabBank` b, `tabBank Account` ba
				SET b.swift_number = ba.swift_number WHERE b.name = ba.bank
			"""
			)
		except Exception:
			mrinimitable.log_error("Bank to Bank Account patch migration failed")

	mrinimitable.reload_doc("accounts", "doctype", "bank_account")
	mrinimitable.reload_doc("accounts", "doctype", "payment_request")
