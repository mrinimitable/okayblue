import mrinimitable


def execute():
	mrinimitable.reload_doc("custom", "doctype", "custom_field", force=True)
	company = mrinimitable.get_all("Company", filters={"country": "India"})
	if not company:
		return

	if mrinimitable.db.exists("Custom Field", {"fieldname": "vehicle_no"}):
		mrinimitable.db.set_value("Custom Field", {"fieldname": "vehicle_no"}, "mandatory_depends_on", "")
