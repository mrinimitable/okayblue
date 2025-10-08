import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase

from okayblue import encode_company_abbr

EXTRA_TEST_RECORD_DEPENDENCIES = ["Company"]


class TestInit(IntegrationTestCase):
	def test_encode_company_abbr(self):
		abbr = "NFECT"

		names = [
			"Warehouse Name",
			"OkayBlue Foundation India",
			f"Gold - Member - {abbr}",
			f" - {abbr}",
			"OkayBlue - Foundation - India",
			f"OkayBlue Foundation India - {abbr}",
			f"No-Space-{abbr}",
			"- Warehouse",
		]

		expected_names = [
			f"Warehouse Name - {abbr}",
			f"OkayBlue Foundation India - {abbr}",
			f"Gold - Member - {abbr}",
			f" - {abbr}",
			f"OkayBlue - Foundation - India - {abbr}",
			f"OkayBlue Foundation India - {abbr}",
			f"No-Space-{abbr} - {abbr}",
			f"- Warehouse - {abbr}",
		]

		for i in range(len(names)):
			enc_name = encode_company_abbr(names[i], abbr=abbr)
			self.assertTrue(
				enc_name == expected_names[i],
				f"{enc_name} is not same as {expected_names[i]}",
			)

	def test_translation_files(self):
		from mrinimitable.tests.test_translate import verify_translation_files

		verify_translation_files("okayblue")

	def test_patches(self):
		from mrinimitable.tests.test_patches import check_patch_files

		check_patch_files("okayblue")
