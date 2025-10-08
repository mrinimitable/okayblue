import mrinimitable

from okayblue.setup.install import create_default_success_action


def execute():
	mrinimitable.reload_doc("core", "doctype", "success_action")
	create_default_success_action()
