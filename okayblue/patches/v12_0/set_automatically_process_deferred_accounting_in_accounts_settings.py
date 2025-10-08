import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "accounts_settings")

	mrinimitable.db.set_single_value("Accounts Settings", "automatically_process_deferred_accounting_entry", 1)
