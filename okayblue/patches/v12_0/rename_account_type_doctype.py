import mrinimitable


def execute():
	mrinimitable.rename_doc("DocType", "Account Type", "Bank Account Type", force=True)
	mrinimitable.rename_doc("DocType", "Account Subtype", "Bank Account Subtype", force=True)
	mrinimitable.reload_doc("accounts", "doctype", "bank_account")
