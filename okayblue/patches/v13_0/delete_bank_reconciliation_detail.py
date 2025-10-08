# Copyright (c) 2019, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.exists("DocType", "Bank Reconciliation Detail") and mrinimitable.db.exists(
		"DocType", "Bank Clearance Detail"
	):
		mrinimitable.delete_doc("DocType", "Bank Reconciliation Detail", force=1)
