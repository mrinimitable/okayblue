import mrinimitable
from mrinimitable.utils import cint


def execute():
	"""Get 'Disable CWIP Accounting value' from Asset Settings, set it in 'Enable Capital Work in Progress Accounting' field
	in Company, delete Asset Settings"""

	if mrinimitable.db.exists("DocType", "Asset Settings"):
		mrinimitable.reload_doctype("Asset Category")
		cwip_value = mrinimitable.db.get_single_value("Asset Settings", "disable_cwip_accounting")

		mrinimitable.db.sql("""UPDATE `tabAsset Category` SET enable_cwip_accounting = %s""", cint(cwip_value))

		mrinimitable.db.sql("""DELETE FROM `tabSingles` where doctype = 'Asset Settings'""")
		mrinimitable.delete_doc_if_exists("DocType", "Asset Settings")
