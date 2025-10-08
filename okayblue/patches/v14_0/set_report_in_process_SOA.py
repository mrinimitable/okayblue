# Copyright (c) 2022, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE

import mrinimitable


def execute():
	process_soa = mrinimitable.qb.DocType("Process Statement Of Accounts")
	q = mrinimitable.qb.update(process_soa).set(process_soa.report, "General Ledger")
	q.run()
