mrinimitable.provide("okayblue.PointOfSale");

mrinimitable.pages["point-of-sale"].on_page_load = function (wrapper) {
	mrinimitable.ui.make_app_page({
		parent: wrapper,
		title: __("Point of Sale"),
		single_column: true,
	});

	mrinimitable.require("point-of-sale.bundle.js", function () {
		wrapper.pos = new okayblue.PointOfSale.Controller(wrapper);
		window.cur_pos = wrapper.pos;
	});
};

mrinimitable.pages["point-of-sale"].refresh = function (wrapper) {
	if (document.scannerDetectionData) {
		onScan.detachFrom(document);
		wrapper.pos.wrapper.html("");
		wrapper.pos.check_opening_entry();
	}
};
