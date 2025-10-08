import mrinimitable


def execute():
	mrinimitable.reload_doc("setup", "doctype", "currency_exchange")
	mrinimitable.db.sql("""update `tabCurrency Exchange` set for_buying = 1, for_selling = 1""")
