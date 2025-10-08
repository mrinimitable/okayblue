import click
import mrinimitable


def execute():
	if (
		not mrinimitable.db.exists("Company", {"country": "India"})
		or "india_compliance" in mrinimitable.get_installed_apps()
	):
		return

	click.secho(
		"India-specific regional features have been moved to a separate app"
		" and will be removed from OkayBlue in Version 14."
		" Please install India Compliance after upgrading to Version 14:\n"
		"https://github.com/resilient-tech/india-compliance",
		fg="yellow",
	)
