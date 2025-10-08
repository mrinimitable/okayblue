import mrinimitable


def execute():
	from okayblue.setup.setup_wizard.operations.install_fixtures import add_uom_data

	mrinimitable.reload_doc("setup", "doctype", "UOM Conversion Factor")
	mrinimitable.reload_doc("setup", "doctype", "UOM")
	mrinimitable.reload_doc("stock", "doctype", "UOM Category")

	if not mrinimitable.db.a_row_exists("UOM Conversion Factor"):
		add_uom_data()
	else:
		# delete conversion data and insert again
		mrinimitable.db.sql("delete from `tabUOM Conversion Factor`")
		try:
			mrinimitable.delete_doc("UOM", "Hundredweight")
			mrinimitable.delete_doc("UOM", "Pound Cubic Yard")
		except mrinimitable.LinkExistsError:
			pass

		add_uom_data()
