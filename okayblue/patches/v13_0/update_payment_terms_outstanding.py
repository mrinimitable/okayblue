# Copyright (c) 2020, Mrinimitable Technologies Pvt. Ltd. and Contributors
# MIT License. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "Payment Schedule")
	if mrinimitable.db.count("Payment Schedule"):
		mrinimitable.db.sql(
			"""
			UPDATE
				`tabPayment Schedule` ps
			SET
				ps.outstanding = (ps.payment_amount - ps.paid_amount)
		"""
		)
