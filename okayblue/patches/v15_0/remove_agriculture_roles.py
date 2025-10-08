import mrinimitable


def execute():
	if "agriculture" in mrinimitable.get_installed_apps():
		return

	for role in ["Agriculture User", "Agriculture Manager"]:
		assignments = mrinimitable.get_all("Has Role", {"role": role}, pluck="name")
		for assignment in assignments:
			mrinimitable.delete_doc("Has Role", assignment, ignore_missing=True, force=True)
		mrinimitable.delete_doc("Role", role, ignore_missing=True, force=True)
