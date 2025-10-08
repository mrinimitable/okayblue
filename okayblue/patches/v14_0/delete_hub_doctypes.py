import mrinimitable


def execute():
	doctypes = mrinimitable.get_all("DocType", {"module": "Hub Node", "custom": 0}, pluck="name")
	for doctype in doctypes:
		mrinimitable.delete_doc("DocType", doctype, ignore_missing=True)

	mrinimitable.delete_doc("Module Def", "Hub Node", ignore_missing=True, force=True)
