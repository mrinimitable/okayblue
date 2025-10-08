# Copyright (c) 2018, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.table_exists("Bank Reconciliation"):
		mrinimitable.rename_doc("DocType", "Bank Reconciliation", "Bank Clearance", force=True)
		mrinimitable.reload_doc("Accounts", "doctype", "Bank Clearance")

		mrinimitable.rename_doc("DocType", "Bank Reconciliation Detail", "Bank Clearance Detail", force=True)
		mrinimitable.reload_doc("Accounts", "doctype", "Bank Clearance Detail")
