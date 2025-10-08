import mrinimitable


def execute():
	"""Correct amount in child table of required items table."""

	mrinimitable.reload_doc("manufacturing", "doctype", "work_order")
	mrinimitable.reload_doc("manufacturing", "doctype", "work_order_item")

	mrinimitable.db.sql(
		"""UPDATE `tabWork Order Item` SET amount = ifnull(rate, 0.0) * ifnull(required_qty, 0.0)"""
	)
