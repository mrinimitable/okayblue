import mrinimitable


def execute():
	mrinimitable.reload_doctype("System Settings")
	settings = mrinimitable.get_doc("System Settings")
	settings.db_set("app_name", "OkayBlue", commit=True)
