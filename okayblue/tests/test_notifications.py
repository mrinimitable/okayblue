# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# MIT License. See license.txt
import unittest

import mrinimitable
from mrinimitable.desk import notifications
from mrinimitable.tests import IntegrationTestCase


class TestNotifications(IntegrationTestCase):
	def test_get_notifications_for_targets(self):
		"""
		Test notification config entries for targets as percentages
		"""

		company = mrinimitable.get_all("Company")[0]
		mrinimitable.db.set_value("Company", company.name, "monthly_sales_target", 10000)
		mrinimitable.db.set_value("Company", company.name, "total_monthly_sales", 1000)

		config = notifications.get_notification_config()
		doc_target_percents = notifications.get_notifications_for_targets(config, {})

		self.assertEqual(doc_target_percents["Company"][company.name], 10)

		mrinimitable.db.set_value("Company", company.name, "monthly_sales_target", 2000)
		mrinimitable.db.set_value("Company", company.name, "total_monthly_sales", 0)

		config = notifications.get_notification_config()
		doc_target_percents = notifications.get_notifications_for_targets(config, {})

		self.assertEqual(doc_target_percents["Company"][company.name], 0)
