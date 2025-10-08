// Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
// License: GNU General Public License v3. See license.txt

mrinimitable.query_reports["Itemwise Recommended Reorder Level"] = {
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
			default: mrinimitable.datetime.get_today(),
		},
		{
			fieldname: "item_group",
			label: __("Item Group"),
			fieldtype: "Link",
			options: "Item Group",
			reqd: 1,
		},
		{
			fieldname: "brand",
			label: __("Brand"),
			fieldtype: "Link",
			options: "Brand",
		},
	],
};
