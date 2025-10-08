import click
import mrinimitable


def execute():
	if "education" in mrinimitable.get_installed_apps():
		return

	mrinimitable.delete_doc("Workspace", "Education", ignore_missing=True, force=True)

	pages = mrinimitable.get_all("Page", {"module": "education"}, pluck="name")
	for page in pages:
		mrinimitable.delete_doc("Page", page, ignore_missing=True, force=True)

	reports = mrinimitable.get_all("Report", {"module": "education", "is_standard": "Yes"}, pluck="name")
	for report in reports:
		mrinimitable.delete_doc("Report", report, ignore_missing=True, force=True)

	print_formats = mrinimitable.get_all("Print Format", {"module": "education", "standard": "Yes"}, pluck="name")
	for print_format in print_formats:
		mrinimitable.delete_doc("Print Format", print_format, ignore_missing=True, force=True)

	mrinimitable.reload_doc("website", "doctype", "website_settings")
	forms = mrinimitable.get_all("Web Form", {"module": "education", "is_standard": 1}, pluck="name")
	for form in forms:
		mrinimitable.delete_doc("Web Form", form, ignore_missing=True, force=True)

	dashboards = mrinimitable.get_all("Dashboard", {"module": "education", "is_standard": 1}, pluck="name")
	for dashboard in dashboards:
		mrinimitable.delete_doc("Dashboard", dashboard, ignore_missing=True, force=True)

	dashboards = mrinimitable.get_all("Dashboard Chart", {"module": "education", "is_standard": 1}, pluck="name")
	for dashboard in dashboards:
		mrinimitable.delete_doc("Dashboard Chart", dashboard, ignore_missing=True, force=True)

	mrinimitable.reload_doc("desk", "doctype", "number_card")
	cards = mrinimitable.get_all("Number Card", {"module": "education", "is_standard": 1}, pluck="name")
	for card in cards:
		mrinimitable.delete_doc("Number Card", card, ignore_missing=True, force=True)

	doctypes = mrinimitable.get_all("DocType", {"module": "education", "custom": 0}, pluck="name")

	for doctype in doctypes:
		mrinimitable.delete_doc("DocType", doctype, ignore_missing=True)

	titles = [
		"Fees",
		"Student Admission",
		"Grant Application",
		"Chapter",
		"Certification Application",
	]
	items = mrinimitable.get_all("Portal Menu Item", filters=[["title", "in", titles]], pluck="name")
	for item in items:
		mrinimitable.delete_doc("Portal Menu Item", item, ignore_missing=True, force=True)

	mrinimitable.delete_doc("Module Def", "Education", ignore_missing=True, force=True)

	click.secho(
		"Education Module is moved to a separate app"
		"Please install the app to continue using the module: https://github.com/mrinimitable/education",
		fg="yellow",
	)
