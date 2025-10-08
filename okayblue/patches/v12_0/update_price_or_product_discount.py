import mrinimitable


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "pricing_rule")

	mrinimitable.db.sql(
		""" UPDATE `tabPricing Rule` SET price_or_product_discount = 'Price'
		WHERE ifnull(price_or_product_discount,'') = '' """
	)
