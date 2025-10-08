# Copyright (c) 2019, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt
import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase


class TestSellingSettings(IntegrationTestCase):
	def test_defaults_populated(self):
		# Setup default values are not populated on migrate, this test checks
		# if setup was completed correctly
		default = mrinimitable.db.get_single_value("Selling Settings", "maintain_same_rate_action")
		self.assertEqual("Stop", default)
