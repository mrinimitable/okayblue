# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable

doctypes = {
	"Price Discount Slab": "Promotional Scheme Price Discount",
	"Product Discount Slab": "Promotional Scheme Product Discount",
	"Apply Rule On Item Code": "Pricing Rule Item Code",
	"Apply Rule On Item Group": "Pricing Rule Item Group",
	"Apply Rule On Brand": "Pricing Rule Brand",
}


def execute():
	for old_doc, new_doc in doctypes.items():
		if not mrinimitable.db.table_exists(new_doc) and mrinimitable.db.table_exists(old_doc):
			mrinimitable.rename_doc("DocType", old_doc, new_doc)
			mrinimitable.reload_doc("accounts", "doctype", mrinimitable.scrub(new_doc))
			mrinimitable.delete_doc("DocType", old_doc)
