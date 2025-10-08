# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable

from okayblue.manufacturing.doctype.work_order.work_order import create_job_card


def execute():
	mrinimitable.reload_doc("manufacturing", "doctype", "work_order")
	mrinimitable.reload_doc("manufacturing", "doctype", "work_order_item")
	mrinimitable.reload_doc("manufacturing", "doctype", "job_card")
	mrinimitable.reload_doc("manufacturing", "doctype", "job_card_item")

	fieldname = mrinimitable.db.get_value(
		"DocField", {"fieldname": "work_order", "parent": "Timesheet"}, "fieldname"
	)
	if not fieldname:
		fieldname = mrinimitable.db.get_value(
			"DocField", {"fieldname": "production_order", "parent": "Timesheet"}, "fieldname"
		)
		if not fieldname:
			return

	for d in mrinimitable.get_all(
		"Timesheet", filters={fieldname: ["!=", ""], "docstatus": 0}, fields=[fieldname, "name"]
	):
		if d[fieldname]:
			doc = mrinimitable.get_doc("Work Order", d[fieldname])
			for row in doc.operations:
				create_job_card(doc, row, auto_create=True)
			mrinimitable.delete_doc("Timesheet", d.name)
