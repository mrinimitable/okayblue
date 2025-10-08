import mrinimitable
from mrinimitable.utils.nestedset import rebuild_tree


def execute():
	mrinimitable.reload_doc("setup", "doctype", "company")
	rebuild_tree("Company")
