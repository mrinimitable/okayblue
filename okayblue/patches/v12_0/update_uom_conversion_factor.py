import mrinimitable


def execute():
	from okayblue.setup.setup_wizard.operations.install_fixtures import add_uom_data

	mrinimitable.reload_doc("setup", "doctype", "UOM Conversion Factor")
	mrinimitable.reload_doc("setup", "doctype", "UOM")
	mrinimitable.reload_doc("stock", "doctype", "UOM Category")

	add_uom_data()
