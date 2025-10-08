# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("setup", "doctype", "party_type")
	party_types = {
		"Customer": "Receivable",
		"Supplier": "Payable",
		"Employee": "Payable",
		"Member": "Receivable",
		"Shareholder": "Payable",
	}

	for party_type, account_type in party_types.items():
		mrinimitable.db.set_value("Party Type", party_type, "account_type", account_type)
