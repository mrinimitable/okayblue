# Copyright (c) 2022, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import mrinimitable


def execute():
	for doctype in ["Purchase Order", "Purchase Receipt", "Purchase Invoice"]:
		tab = mrinimitable.qb.DocType(doctype).as_("tab")
		mrinimitable.qb.update(tab).set(tab.is_old_subcontracting_flow, 1).where(tab.is_subcontracted == 1).run()
