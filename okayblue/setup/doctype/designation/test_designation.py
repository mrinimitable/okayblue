# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

import mrinimitable


def create_designation(**args):
	args = mrinimitable._dict(args)
	if mrinimitable.db.exists("Designation", args.designation_name or "_Test designation"):
		return mrinimitable.get_doc("Designation", args.designation_name or "_Test designation")

	designation = mrinimitable.get_doc(
		{
			"doctype": "Designation",
			"designation_name": args.designation_name or "_Test designation",
			"description": args.description or "_Test description",
		}
	)
	designation.save()
	return designation
