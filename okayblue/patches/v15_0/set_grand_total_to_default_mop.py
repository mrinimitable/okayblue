import mrinimitable


def execute():
	if mrinimitable.db.has_column("POS Profile", "disable_grand_total_to_default_mop"):
		POSProfile = mrinimitable.qb.DocType("POS Profile")

		mrinimitable.qb.update(POSProfile).set(POSProfile.set_grand_total_to_default_mop, 1).where(
			POSProfile.disable_grand_total_to_default_mop == 0
		).run()
