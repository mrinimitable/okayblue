import mrinimitable
from mrinimitable import _
from mrinimitable.utils.nestedset import rebuild_tree


def execute():
	"""assign lft and rgt appropriately"""
	mrinimitable.reload_doc("setup", "doctype", "department")
	if not mrinimitable.db.exists("Department", _("All Departments")):
		mrinimitable.get_doc(
			{"doctype": "Department", "department_name": _("All Departments"), "is_group": 1}
		).insert(ignore_permissions=True, ignore_mandatory=True)

	mrinimitable.db.sql(
		"""update `tabDepartment` set parent_department = '{}'
		where is_group = 0""".format(_("All Departments"))
	)

	rebuild_tree("Department")
