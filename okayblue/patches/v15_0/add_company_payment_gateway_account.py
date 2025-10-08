import mrinimitable


def execute():
	for gateway_account in mrinimitable.get_list("Payment Gateway Account", fields=["name", "payment_account"]):
		company = mrinimitable.db.get_value("Account", gateway_account.payment_account, "company")
		mrinimitable.db.set_value("Payment Gateway Account", gateway_account.name, "company", company)
