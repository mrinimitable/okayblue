mrinimitable.pages["visual-plant-floor"].on_page_load = function (wrapper) {
	var page = mrinimitable.ui.make_app_page({
		parent: wrapper,
		title: "Visual Plant Floor",
		single_column: true,
	});

	mrinimitable.visual_plant_floor = new mrinimitable.ui.VisualPlantFloor(
		{ wrapper: $(wrapper).find(".layout-main-section") },
		wrapper.page
	);
};
