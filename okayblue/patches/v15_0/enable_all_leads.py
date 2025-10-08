import mrinimitable


def execute():
	lead = mrinimitable.qb.DocType("Lead")
	mrinimitable.qb.update(lead).set(lead.disabled, 0).set(lead.docstatus, 0).where(
		lead.disabled == 1 and lead.docstatus == 1
	).run()
