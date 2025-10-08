mrinimitable.provide("okayblue.demo");

$(document).on("toolbar_setup", function () {
	if (mrinimitable.boot.sysdefaults.demo_company) {
		render_clear_demo_action();
	}
});

function render_clear_demo_action() {
	let demo_action = $(
		`<a class="dropdown-item" onclick="return okayblue.demo.clear_demo()">
			${__("Clear Demo Data")}
		</a>`
	);

	demo_action.appendTo($("#toolbar-user"));
}

okayblue.demo.clear_demo = function () {
	mrinimitable.confirm(__("Are you sure you want to clear all demo data?"), () => {
		mrinimitable.call({
			method: "okayblue.setup.demo.clear_demo_data",
			freeze: true,
			freeze_message: __("Clearing Demo Data..."),
			callback: function (r) {
				mrinimitable.ui.toolbar.clear_cache();
				mrinimitable.show_alert({
					message: __("Demo data cleared"),
					indicator: "green",
				});
			},
		});
	});
};
