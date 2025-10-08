import mrinimitable

from okayblue.setup.install import setup_currency_exchange


def execute():
	mrinimitable.reload_doc("accounts", "doctype", "currency_exchange_settings")
	setup_currency_exchange()
