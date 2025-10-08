# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("assets", "doctype", "Location")
	for dt in (
		"Account",
		"Cost Center",
		"File",
		"Employee",
		"Location",
		"Task",
		"Customer Group",
		"Sales Person",
		"Territory",
	):
		mrinimitable.reload_doctype(dt)
		mrinimitable.get_doc("DocType", dt).run_module_method("on_doctype_update")
