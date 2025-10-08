# Copyright (c) 2023, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE


import mrinimitable
from pypika.terms import ExistsCriterion


def execute():
	pl = mrinimitable.qb.DocType("Pick List")
	se = mrinimitable.qb.DocType("Stock Entry")
	dn = mrinimitable.qb.DocType("Delivery Note")

	(
		mrinimitable.qb.update(pl).set(
			pl.status,
			(
				mrinimitable.qb.terms.Case()
				.when(pl.docstatus == 0, "Draft")
				.when(pl.docstatus == 2, "Cancelled")
				.else_("Completed")
			),
		)
	).run()

	(
		mrinimitable.qb.update(pl)
		.set(pl.status, "Open")
		.where(
			(
				ExistsCriterion(
					mrinimitable.qb.from_(se).select(se.name).where((se.docstatus == 1) & (se.pick_list == pl.name))
				)
				| ExistsCriterion(
					mrinimitable.qb.from_(dn).select(dn.name).where((dn.docstatus == 1) & (dn.pick_list == pl.name))
				)
			).negate()
			& (pl.docstatus == 1)
		)
	).run()
