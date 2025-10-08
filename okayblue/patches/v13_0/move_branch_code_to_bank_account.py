# Copyright (c) 2019, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "bank_account")
	mrinimitable.reload_doc("accounts", "doctype", "bank")

	if mrinimitable.db.has_column("Bank", "branch_code") and mrinimitable.db.has_column("Bank Account", "branch_code"):
		mrinimitable.db.sql(
			"""UPDATE `tabBank` b, `tabBank Account` ba
			SET ba.branch_code = b.branch_code
			WHERE ba.bank = b.name AND
			ifnull(b.branch_code, '') != '' AND ifnull(ba.branch_code, '') = ''"""
		)
