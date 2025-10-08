# Copyright (c) 2022, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt

import mrinimitable
from mrinimitable.tests import IntegrationTestCase

from okayblue.accounts.report.bank_reconciliation_statement.bank_reconciliation_statement import (
	execute,
)
from okayblue.tests.utils import if_lending_app_installed


class TestBankReconciliationStatement(IntegrationTestCase):
	@if_lending_app_installed
	def test_loan_entries_in_bank_reco_statement(self):
		from lending.loan_management.doctype.loan.test_loan import create_loan_accounts

		from okayblue.accounts.doctype.bank_transaction.test_bank_transaction import (
			create_loan_and_repayment,
		)

		create_loan_accounts()

		repayment_entry = create_loan_and_repayment()

		filters = mrinimitable._dict(
			{
				"company": "Test Company",
				"account": "Payment Account - _TC",
				"report_date": "2018-10-30",
			}
		)
		result = execute(filters)

		self.assertEqual(result[1][0].payment_entry, repayment_entry.name)
