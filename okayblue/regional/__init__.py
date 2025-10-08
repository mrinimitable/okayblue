# Copyright (c) 2018, Mrinimitable Technologies and contributors
# For license information, please see license.txt


import mrinimitable
from mrinimitable import _

from okayblue import get_region


def check_deletion_permission(doc, method):
	region = get_region(doc.company)
	if region in ["Nepal"] and doc.docstatus != 0:
		mrinimitable.throw(_("Deletion is not permitted for country {0}").format(region))
