import mrinimitable


def execute():
	modules = ["Hotels", "Restaurant"]

	for module in modules:
		mrinimitable.delete_doc("Module Def", module, ignore_missing=True, force=True)

		mrinimitable.delete_doc("Workspace", module, ignore_missing=True, force=True)

		reports = mrinimitable.get_all("Report", {"module": module, "is_standard": "Yes"}, pluck="name")
		for report in reports:
			mrinimitable.delete_doc("Report", report, ignore_missing=True, force=True)

		dashboards = mrinimitable.get_all("Dashboard", {"module": module, "is_standard": 1}, pluck="name")
		for dashboard in dashboards:
			mrinimitable.delete_doc("Dashboard", dashboard, ignore_missing=True, force=True)

		doctypes = mrinimitable.get_all("DocType", {"module": module, "custom": 0}, pluck="name")
		for doctype in doctypes:
			mrinimitable.delete_doc("DocType", doctype, ignore_missing=True)

	custom_fields = [
		{"dt": "Sales Invoice", "fieldname": "restaurant"},
		{"dt": "Sales Invoice", "fieldname": "restaurant_table"},
		{"dt": "Price List", "fieldname": "restaurant_menu"},
	]

	for field in custom_fields:
		custom_field = mrinimitable.db.get_value("Custom Field", field)
		mrinimitable.delete_doc("Custom Field", custom_field, ignore_missing=True)
