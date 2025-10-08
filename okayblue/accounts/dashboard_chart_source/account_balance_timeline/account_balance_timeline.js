mrinimitable.provide("mrinimitable.dashboards.chart_sources");

mrinimitable.dashboards.chart_sources["Account Balance Timeline"] = {
	method: "okayblue.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get",
	filters: [
		{
			fieldname: "company",
			label: __("Company"),
			fieldtype: "Link",
			options: "Company",
			default: mrinimitable.defaults.get_user_default("Company"),
			reqd: 1,
		},
		{
			fieldname: "account",
			label: __("Account"),
			fieldtype: "Link",
			options: "Account",
			reqd: 1,
		},
	],
};
