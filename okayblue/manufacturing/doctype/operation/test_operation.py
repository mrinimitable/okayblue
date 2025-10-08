# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# See license.txt
import unittest

import mrinimitable
from mrinimitable.tests import IntegrationTestCase


class TestOperation(IntegrationTestCase):
	pass


def make_operation(*args, **kwargs):
	args = args if args else kwargs
	if isinstance(args, tuple):
		args = args[0]

	args = mrinimitable._dict(args)

	if not mrinimitable.db.exists("Operation", args.operation):
		doc = mrinimitable.get_doc(
			{"doctype": "Operation", "name": args.operation, "workstation": args.workstation}
		)
		doc.insert()
		return doc

	return mrinimitable.get_doc("Operation", args.operation)
