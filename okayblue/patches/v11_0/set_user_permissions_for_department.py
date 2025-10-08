import mrinimitable


def execute():
	user_permissions = mrinimitable.db.sql(
		"""select name, for_value from `tabUser Permission`
        where allow='Department'""",
		as_dict=1,
	)
	for d in user_permissions:
		user_permission = mrinimitable.get_doc("User Permission", d.name)
		for new_dept in mrinimitable.db.sql(
			"""select name from tabDepartment
            where ifnull(company, '') != '' and department_name=%s""",
			d.for_value,
		):
			try:
				new_user_permission = mrinimitable.copy_doc(user_permission)
				new_user_permission.for_value = new_dept[0]
				new_user_permission.save()
			except mrinimitable.DuplicateEntryError:
				pass

	mrinimitable.reload_doc("hr", "doctype", "department")
	mrinimitable.db.sql("update tabDepartment set disabled=1 where ifnull(company, '') = ''")
