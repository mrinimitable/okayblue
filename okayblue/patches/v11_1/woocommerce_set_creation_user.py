import mrinimitable
from mrinimitable.utils import cint


def execute():
	mrinimitable.reload_doc("okayblue_integrations", "doctype", "woocommerce_settings")
	doc = mrinimitable.get_doc("Woocommerce Settings")

	if cint(doc.enable_sync):
		doc.creation_user = doc.modified_by
		doc.save(ignore_permissions=True)
