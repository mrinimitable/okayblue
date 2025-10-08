// Copyright (c) 2016, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

mrinimitable.query_reports["YouTube Interactions"] = {
	filters: [
		{
			fieldname: "from_date",
			label: __("From Date"),
			fieldtype: "Date",
			default: mrinimitable.datetime.add_months(mrinimitable.datetime.now_date(), -12),
		},
		{
			fieldname: "to_date",
			label: __("To Date"),
			fieldtype: "Date",
			default: mrinimitable.datetime.now_date(),
		},
	],
};
