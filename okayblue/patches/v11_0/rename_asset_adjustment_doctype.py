# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.table_exists("Asset Adjustment") and not mrinimitable.db.table_exists("Asset Value Adjustment"):
		mrinimitable.rename_doc("DocType", "Asset Adjustment", "Asset Value Adjustment", force=True)
		mrinimitable.reload_doc("assets", "doctype", "asset_value_adjustment")
