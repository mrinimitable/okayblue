import mrinimitable
from mrinimitable.query_builder import DocType


def execute():
	POSInvoice = DocType("POS Invoice")

	mrinimitable.qb.update(POSInvoice).set(POSInvoice.status, "Cancelled").where(POSInvoice.docstatus == 2).run()
