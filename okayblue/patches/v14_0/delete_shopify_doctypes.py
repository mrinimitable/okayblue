import mrinimitable


def execute():
	mrinimitable.delete_doc("DocType", "Shopify Settings", ignore_missing=True)
	mrinimitable.delete_doc("DocType", "Shopify Log", ignore_missing=True)
