# Copyright (c) 2019, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable

from okayblue.regional.united_arab_emirates.setup import make_custom_fields


def execute():
	company = mrinimitable.get_all("Company", filters={"country": ["in", ["Saudi Arabia", "United Arab Emirates"]]})
	if not company:
		return

	mrinimitable.reload_doc("accounts", "doctype", "pos_invoice")
	mrinimitable.reload_doc("accounts", "doctype", "pos_invoice_item")

	make_custom_fields()
