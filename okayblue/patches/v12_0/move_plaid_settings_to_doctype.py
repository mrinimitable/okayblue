# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("okayblue_integrations", "doctype", "plaid_settings")
	plaid_settings = mrinimitable.get_single("Plaid Settings")
	if plaid_settings.enabled:
		if not (mrinimitable.conf.plaid_client_id and mrinimitable.conf.plaid_env and mrinimitable.conf.plaid_secret):
			plaid_settings.enabled = 0
		else:
			plaid_settings.update(
				{
					"plaid_client_id": mrinimitable.conf.plaid_client_id,
					"plaid_env": mrinimitable.conf.plaid_env,
					"plaid_secret": mrinimitable.conf.plaid_secret,
				}
			)
		plaid_settings.flags.ignore_mandatory = True
		plaid_settings.save()
