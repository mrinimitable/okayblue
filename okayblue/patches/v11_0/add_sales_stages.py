import mrinimitable

from okayblue.setup.setup_wizard.operations.install_fixtures import add_sale_stages


def execute():
	mrinimitable.reload_doc("crm", "doctype", "sales_stage")

	mrinimitable.local.lang = mrinimitable.db.get_default("lang") or "en"

	add_sale_stages()
