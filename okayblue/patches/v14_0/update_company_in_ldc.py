# Copyright (c) 2023, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE


import mrinimitable

from okayblue import get_default_company


def execute():
	company = get_default_company()
	if company:
		for d in mrinimitable.get_all("Lower Deduction Certificate", pluck="name"):
			mrinimitable.db.set_value("Lower Deduction Certificate", d, "company", company, update_modified=False)
