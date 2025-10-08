# Copyright (c) 2018, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable

from okayblue.setup.doctype.company.company import install_country_fixtures


def execute():
	mrinimitable.reload_doc("regional", "report", "fichier_des_ecritures_comptables_[fec]")
	for d in mrinimitable.get_all("Company", filters={"country": "France"}):
		install_country_fixtures(d.name)
