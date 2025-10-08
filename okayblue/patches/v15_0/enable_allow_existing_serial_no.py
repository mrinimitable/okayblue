import mrinimitable


def execute():
	if mrinimitable.get_all("Company", filters={"country": "India"}, limit=1):
		mrinimitable.db.set_single_value("Stock Settings", "allow_existing_serial_no", 1)
