import mrinimitable


def execute():
	if "agriculture" in mrinimitable.get_installed_apps():
		return

	mrinimitable.delete_doc("Module Def", "Agriculture", ignore_missing=True, force=True)

	mrinimitable.delete_doc("Workspace", "Agriculture", ignore_missing=True, force=True)

	reports = mrinimitable.get_all("Report", {"module": "agriculture", "is_standard": "Yes"}, pluck="name")
	for report in reports:
		mrinimitable.delete_doc("Report", report, ignore_missing=True, force=True)

	dashboards = mrinimitable.get_all("Dashboard", {"module": "agriculture", "is_standard": 1}, pluck="name")
	for dashboard in dashboards:
		mrinimitable.delete_doc("Dashboard", dashboard, ignore_missing=True, force=True)

	doctypes = mrinimitable.get_all("DocType", {"module": "agriculture", "custom": 0}, pluck="name")
	for doctype in doctypes:
		mrinimitable.delete_doc("DocType", doctype, ignore_missing=True)

	mrinimitable.delete_doc("Module Def", "Agriculture", ignore_missing=True, force=True)
