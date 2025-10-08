import mrinimitable


def execute():
	bom = mrinimitable.qb.DocType("BOM")

	(
		mrinimitable.qb.update(bom).set(bom.transfer_material_against, "Work Order").where(bom.with_operations == 0)
	).run()
