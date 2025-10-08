// Copyright (c) 2016, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

mrinimitable.query_reports["Procurement Tracker"] = {
	filters: [
		{
			fieldname: "company",
			label: __("Company"),
			fieldtype: "Link",
			options: "Company",
			default: mrinimitable.defaults.get_user_default("Company"),
		},
		{
			fieldname: "cost_center",
			label: __("Cost Center"),
			fieldtype: "Link",
			options: "Cost Center",
		},
		{
			fieldname: "project",
			label: __("Project"),
			fieldtype: "Link",
			options: "Project",
		},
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
