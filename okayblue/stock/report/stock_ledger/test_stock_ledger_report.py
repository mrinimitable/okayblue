# Copyright (c) 2022, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt

import mrinimitable
from mrinimitable.tests import IntegrationTestCase
from mrinimitable.utils import add_days, today

from okayblue.maintenance.doctype.maintenance_schedule.test_maintenance_schedule import (
	make_serial_item_with_serial,
)


class TestStockLedgerReeport(IntegrationTestCase):
	def setUp(self) -> None:
		make_serial_item_with_serial(self, "_Test Stock Report Serial Item")
		self.filters = mrinimitable._dict(
			company="_Test Company",
			from_date=today(),
			to_date=add_days(today(), 30),
			item_code=["_Test Stock Report Serial Item"],
		)

	def tearDown(self) -> None:
		mrinimitable.db.rollback()
