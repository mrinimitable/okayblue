# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.table_exists("POS Closing Voucher"):
		if not mrinimitable.db.exists("DocType", "POS Closing Entry"):
			mrinimitable.rename_doc("DocType", "POS Closing Voucher", "POS Closing Entry", force=True)

		if not mrinimitable.db.exists("DocType", "POS Closing Entry Taxes"):
			mrinimitable.rename_doc("DocType", "POS Closing Voucher Taxes", "POS Closing Entry Taxes", force=True)

		if not mrinimitable.db.exists("DocType", "POS Closing Voucher Details"):
			mrinimitable.rename_doc(
				"DocType", "POS Closing Voucher Details", "POS Closing Entry Detail", force=True
			)

		mrinimitable.reload_doc("Accounts", "doctype", "POS Closing Entry")
		mrinimitable.reload_doc("Accounts", "doctype", "POS Closing Entry Taxes")
		mrinimitable.reload_doc("Accounts", "doctype", "POS Closing Entry Detail")

	if mrinimitable.db.exists("DocType", "POS Closing Voucher"):
		mrinimitable.delete_doc("DocType", "POS Closing Voucher")
		mrinimitable.delete_doc("DocType", "POS Closing Voucher Taxes")
		mrinimitable.delete_doc("DocType", "POS Closing Voucher Details")
		mrinimitable.delete_doc("DocType", "POS Closing Voucher Invoices")
