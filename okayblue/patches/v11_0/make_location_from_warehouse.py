# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable
from mrinimitable.utils.nestedset import rebuild_tree


def execute():
	if not mrinimitable.db.get_value("Asset", {"docstatus": ("<", 2)}, "name"):
		return
	mrinimitable.reload_doc("assets", "doctype", "location")
	mrinimitable.reload_doc("stock", "doctype", "warehouse")

	for d in mrinimitable.get_all(
		"Warehouse", fields=["warehouse_name", "is_group", "parent_warehouse"], order_by="lft asc"
	):
		try:
			loc = mrinimitable.new_doc("Location")
			loc.location_name = d.warehouse_name
			loc.is_group = d.is_group
			loc.flags.ignore_mandatory = True
			if d.parent_warehouse:
				loc.parent_location = get_parent_warehouse_name(d.parent_warehouse)

			loc.save(ignore_permissions=True)
		except mrinimitable.DuplicateEntryError:
			continue

	rebuild_tree("Location")


def get_parent_warehouse_name(warehouse):
	return mrinimitable.db.get_value("Warehouse", warehouse, "warehouse_name")
