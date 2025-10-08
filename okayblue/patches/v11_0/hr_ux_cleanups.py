import mrinimitable


def execute():
	mrinimitable.reload_doctype("Employee")
	mrinimitable.db.sql("update tabEmployee set first_name = employee_name")

	# update holiday list
	mrinimitable.reload_doctype("Holiday List")
	for holiday_list in mrinimitable.get_all("Holiday List"):
		holiday_list = mrinimitable.get_doc("Holiday List", holiday_list.name)
		holiday_list.db_set("total_holidays", len(holiday_list.holidays), update_modified=False)
