import mrinimitable

from okayblue.regional.united_arab_emirates.setup import make_custom_fields


def execute():
	if not mrinimitable.db.get_value("Company", {"country": "United Arab Emirates"}):
		return

	make_custom_fields()
