# Copyright(c) 2020, Mrinimitable Technologies Pvt.Ltd.and Contributors
# License: GNU General Public License v3.See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("stock", "doctype", "stock_entry")
	if mrinimitable.db.has_column("Stock Entry", "add_to_transit"):
		mrinimitable.db.sql(
			"""
            UPDATE `tabStock Entry` SET
            stock_entry_type = 'Material Transfer',
            purpose = 'Material Transfer',
            add_to_transit = 1 WHERE stock_entry_type = 'Send to Warehouse'
            """
		)

		mrinimitable.db.sql(
			"""UPDATE `tabStock Entry` SET
            stock_entry_type = 'Material Transfer',
            purpose = 'Material Transfer'
            WHERE stock_entry_type = 'Receive at Warehouse'
            """
		)

		mrinimitable.reload_doc("stock", "doctype", "warehouse_type")
		if not mrinimitable.db.exists("Warehouse Type", "Transit"):
			doc = mrinimitable.new_doc("Warehouse Type")
			doc.name = "Transit"
			doc.insert()

		mrinimitable.reload_doc("stock", "doctype", "stock_entry_type")
		mrinimitable.delete_doc_if_exists("Stock Entry Type", "Send to Warehouse")
		mrinimitable.delete_doc_if_exists("Stock Entry Type", "Receive at Warehouse")
