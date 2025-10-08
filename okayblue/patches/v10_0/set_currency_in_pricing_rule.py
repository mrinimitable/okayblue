import mrinimitable


def execute():
	mrinimitable.reload_doctype("Pricing Rule")

	currency = mrinimitable.db.get_default("currency")
	for doc in mrinimitable.get_all("Pricing Rule", fields=["company", "name"]):
		if doc.company:
			currency = mrinimitable.get_cached_value("Company", doc.company, "default_currency")

		mrinimitable.db.sql("""update `tabPricing Rule` set currency = %s where name = %s""", (currency, doc.name))
