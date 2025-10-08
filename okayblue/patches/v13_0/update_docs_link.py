# Copyright (c) 2023, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE


import mrinimitable


def execute():
	navbar_settings = mrinimitable.get_single("Navbar Settings")
	for item in navbar_settings.help_dropdown:
		if item.is_standard and item.route == "https://okayblue.com/docs/user/manual":
			item.route = "https://docs.okayblue.com/docs/v14/user/manual/en/introduction"

	navbar_settings.save()
