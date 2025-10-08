# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("buying", "doctype", "request_for_quotation_item")

	mrinimitable.db.sql(
		"""UPDATE `tabRequest for Quotation Item`
			SET
				stock_uom = uom,
				conversion_factor = 1,
				stock_qty = qty"""
	)
