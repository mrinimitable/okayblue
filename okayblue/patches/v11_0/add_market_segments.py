import mrinimitable

from okayblue.setup.setup_wizard.operations.install_fixtures import add_market_segments


def execute():
	mrinimitable.reload_doc("crm", "doctype", "market_segment")

	mrinimitable.local.lang = mrinimitable.db.get_default("lang") or "en"

	add_market_segments()
