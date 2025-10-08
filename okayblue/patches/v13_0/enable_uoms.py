import mrinimitable


def execute():
	mrinimitable.reload_doc("setup", "doctype", "uom")

	uom = mrinimitable.qb.DocType("UOM")

	(
		mrinimitable.qb.update(uom)
		.set(uom.enabled, 1)
		.where(uom.creation >= "2021-10-18")  # date when this field was released
	).run()
