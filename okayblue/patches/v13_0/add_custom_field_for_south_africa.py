# Copyright (c) 2020, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt

import mrinimitable

from okayblue.regional.south_africa.setup import add_permissions, make_custom_fields


def execute():
	company = mrinimitable.get_all("Company", filters={"country": "South Africa"})
	if not company:
		return

	mrinimitable.reload_doc("regional", "doctype", "south_africa_vat_settings")
	mrinimitable.reload_doc("regional", "report", "vat_audit_report")
	mrinimitable.reload_doc("accounts", "doctype", "south_africa_vat_account")

	make_custom_fields()
	add_permissions()
