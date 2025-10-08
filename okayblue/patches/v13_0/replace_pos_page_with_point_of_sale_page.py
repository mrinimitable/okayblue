import mrinimitable


def execute():
	if mrinimitable.db.exists("Page", "point-of-sale"):
		mrinimitable.rename_doc("Page", "pos", "point-of-sale", 1, 1)
