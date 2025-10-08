# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors and Contributors
# See license.txt
import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase

from okayblue.projects.doctype.activity_cost.activity_cost import DuplicationError
from okayblue.tests.utils import OkayBlueTestSuite


class TestActivityCost(OkayBlueTestSuite):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		# TODO: only 1 employee is required
		cls.make_employees()

	def test_duplication(self):
		mrinimitable.db.sql("delete from `tabActivity Cost`")
		activity_cost1 = mrinimitable.new_doc("Activity Cost")
		activity_cost1.update(
			{
				"employee": self.employees[0].name,
				"employee_name": self.employees[0].first_name,
				"activity_type": "_Test Activity Type 1",
				"billing_rate": 100,
				"costing_rate": 50,
			}
		)
		activity_cost1.insert()
		activity_cost2 = mrinimitable.copy_doc(activity_cost1)
		self.assertRaises(DuplicationError, activity_cost2.insert)
		mrinimitable.db.sql("delete from `tabActivity Cost`")
