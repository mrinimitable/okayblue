import mrinimitable


def execute():
	name = mrinimitable.db.sql(
		""" select name from `tabPatch Log` \
		where \
			patch like 'execute:mrinimitable.db.sql("update `tabProduction Order` pro set description%' """
	)
	if not name:
		mrinimitable.db.sql(
			"update `tabProduction Order` pro \
			set \
				description = (select description from tabItem where name=pro.production_item) \
			where \
				ifnull(description, '') = ''"
		)
