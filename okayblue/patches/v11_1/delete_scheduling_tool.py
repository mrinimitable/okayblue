# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.exists("DocType", "Scheduling Tool"):
		mrinimitable.delete_doc("DocType", "Scheduling Tool", ignore_permissions=True)
