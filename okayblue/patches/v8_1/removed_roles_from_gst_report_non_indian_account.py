# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.exists("Company", {"country": "India"}):
		return

	mrinimitable.reload_doc("core", "doctype", "has_role")
	mrinimitable.db.sql(
		"""
		delete from
			`tabHas Role`
		where
			parenttype = 'Report' and parent in('GST Sales Register',
				'GST Purchase Register', 'GST Itemised Sales Register',
				'GST Itemised Purchase Register', 'Eway Bill')
		"""
	)
