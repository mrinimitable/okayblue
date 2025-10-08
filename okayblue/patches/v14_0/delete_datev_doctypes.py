import mrinimitable


def execute():
	install_apps = mrinimitable.get_installed_apps()
	if "okayblue_datev_uo" in install_apps or "okayblue_datev" in install_apps:
		return

	# doctypes
	mrinimitable.delete_doc("DocType", "DATEV Settings", ignore_missing=True, force=True)

	# reports
	mrinimitable.delete_doc("Report", "DATEV", ignore_missing=True, force=True)
