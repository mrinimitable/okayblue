# Copyright (c) 2019, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt
import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase


class TestIssuePriority(IntegrationTestCase):
	def test_priorities(self):
		make_priorities()
		priorities = mrinimitable.get_list("Issue Priority")

		for priority in priorities:
			self.assertIn(priority.name, ["Low", "Medium", "High"])


def make_priorities():
	insert_priority("Low")
	insert_priority("Medium")
	insert_priority("High")


def insert_priority(name):
	if not mrinimitable.db.exists("Issue Priority", name):
		mrinimitable.get_doc({"doctype": "Issue Priority", "name": name}).insert(ignore_permissions=True)
