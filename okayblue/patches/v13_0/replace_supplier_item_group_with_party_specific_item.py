# Copyright (c) 2019, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt

import mrinimitable


def execute():
	if mrinimitable.db.table_exists("Supplier Item Group"):
		mrinimitable.reload_doc("selling", "doctype", "party_specific_item")
		sig = mrinimitable.db.get_all("Supplier Item Group", fields=["name", "supplier", "item_group"])
		for item in sig:
			psi = mrinimitable.new_doc("Party Specific Item")
			psi.party_type = "Supplier"
			psi.party = item.supplier
			psi.restrict_based_on = "Item Group"
			psi.based_on_value = item.item_group
			psi.insert()
