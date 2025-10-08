# Copyright (c) 2019, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt

import mrinimitable

from okayblue.regional.united_arab_emirates.setup import setup


def execute():
	company = mrinimitable.get_all("Company", filters={"country": "United Arab Emirates"})
	if not company:
		return

	mrinimitable.reload_doc("regional", "report", "uae_vat_201")
	mrinimitable.reload_doc("regional", "doctype", "uae_vat_settings")
	mrinimitable.reload_doc("regional", "doctype", "uae_vat_account")

	setup()
