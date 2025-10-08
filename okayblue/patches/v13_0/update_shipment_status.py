import mrinimitable


def execute():
	mrinimitable.reload_doc("stock", "doctype", "shipment")

	# update submitted status
	mrinimitable.db.sql(
		"""UPDATE `tabShipment`
					SET status = "Submitted"
					WHERE status = "Draft" AND docstatus = 1"""
	)

	# update cancelled status
	mrinimitable.db.sql(
		"""UPDATE `tabShipment`
					SET status = "Cancelled"
					WHERE status = "Draft" AND docstatus = 2"""
	)
