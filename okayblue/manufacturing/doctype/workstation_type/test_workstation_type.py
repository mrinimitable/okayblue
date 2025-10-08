# Copyright (c) 2022, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt

import mrinimitable
from mrinimitable.tests import IntegrationTestCase


class TestWorkstationType(IntegrationTestCase):
	pass


def create_workstation_type(**args):
	args = mrinimitable._dict(args)

	if workstation_type := mrinimitable.db.exists("Workstation Type", args.workstation_type):
		return mrinimitable.get_doc("Workstation Type", workstation_type)
	else:
		doc = mrinimitable.new_doc("Workstation Type")
		doc.update(args)
		doc.insert()
		return doc
