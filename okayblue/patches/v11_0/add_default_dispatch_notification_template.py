import os

import mrinimitable
from mrinimitable import _


def execute():
	mrinimitable.reload_doc("email", "doctype", "email_template")
	mrinimitable.reload_doc("stock", "doctype", "delivery_settings")

	if not mrinimitable.db.exists("Email Template", _("Dispatch Notification")):
		base_path = mrinimitable.get_app_path("okayblue", "stock", "doctype")
		response = mrinimitable.read_file(
			os.path.join(base_path, "delivery_trip/dispatch_notification_template.html")
		)

		mrinimitable.get_doc(
			{
				"doctype": "Email Template",
				"name": _("Dispatch Notification"),
				"response": response,
				"subject": _("Your order is out for delivery!"),
				"owner": mrinimitable.session.user,
			}
		).insert(ignore_permissions=True)

	delivery_settings = mrinimitable.get_doc("Delivery Settings")
	delivery_settings.dispatch_template = _("Dispatch Notification")
	delivery_settings.flags.ignore_links = True
	delivery_settings.save()
