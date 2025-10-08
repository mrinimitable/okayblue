# Copyright (c) 2021, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt
import mrinimitable

from okayblue.controllers.status_updater import OverAllowanceError


def execute():
	mrinimitable.reload_doc("stock", "doctype", "purchase_receipt")
	mrinimitable.reload_doc("stock", "doctype", "purchase_receipt_item")
	mrinimitable.reload_doc("stock", "doctype", "delivery_note")
	mrinimitable.reload_doc("stock", "doctype", "delivery_note_item")
	mrinimitable.reload_doc("stock", "doctype", "stock_settings")

	def update_from_return_docs(doctype):
		for return_doc in mrinimitable.get_all(
			doctype, filters={"is_return": 1, "docstatus": 1, "return_against": ("!=", "")}
		):
			# Update original receipt/delivery document from return
			return_doc = mrinimitable.get_cached_doc(doctype, return_doc.name)
			try:
				return_doc.update_prevdoc_status()
			except OverAllowanceError:
				mrinimitable.db.rollback()
				continue

			return_against = mrinimitable.get_doc(doctype, return_doc.return_against)
			return_against.update_billing_status()
			mrinimitable.db.commit()

	# Set received qty in stock uom in PR, as returned qty is checked against it
	mrinimitable.db.sql(
		""" update `tabPurchase Receipt Item`
		set received_stock_qty = received_qty * conversion_factor
		where docstatus = 1 """
	)

	for doctype in ("Purchase Receipt", "Delivery Note"):
		update_from_return_docs(doctype)
