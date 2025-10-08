// Copyright (c) 2016, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt
mrinimitable.query_reports["Lead Owner Efficiency"] = {
	filters: [
		{
			fieldname: "from_date",
			label: __("From Date"),
			fieldtype: "Date",
			default: okayblue.utils.get_fiscal_year(mrinimitable.datetime.get_today(), true)[1],
		},
		{
			fieldname: "to_date",
			label: __("To Date"),
			fieldtype: "Date",
			default: okayblue.utils.get_fiscal_year(mrinimitable.datetime.get_today(), true)[2],
		},
	],
};
