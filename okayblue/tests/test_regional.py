import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase

import okayblue


@okayblue.allow_regional
def test_method():
	return "original"


class TestInit(IntegrationTestCase):
	def test_regional_overrides(self):
		mrinimitable.flags.country = "Maldives"
		self.assertEqual(test_method(), "original")
