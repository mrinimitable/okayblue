import mrinimitable


def execute():
	company = mrinimitable.get_all("Company", filters={"country": "India"})
	if not company:
		return

	mrinimitable.reload_doc("regional", "doctype", "lower_deduction_certificate")

	ldc = mrinimitable.qb.DocType("Lower Deduction Certificate").as_("ldc")
	supplier = mrinimitable.qb.DocType("Supplier")

	mrinimitable.qb.update(ldc).inner_join(supplier).on(ldc.supplier == supplier.name).set(
		ldc.tax_withholding_category, supplier.tax_withholding_category
	).where(ldc.tax_withholding_category.isnull()).run()
