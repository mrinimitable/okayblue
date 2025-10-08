# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	for report in ["Delayed Order Item Summary", "Delayed Order Summary"]:
		if mrinimitable.db.exists("Report", report):
			mrinimitable.delete_doc("Report", report)
