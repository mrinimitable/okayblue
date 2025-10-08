import click
import mrinimitable


def execute():
	if "hrms" in mrinimitable.get_installed_apps():
		return

	click.secho(
		"HR and Payroll modules have been moved to a separate app"
		" and will be removed from OkayBlue in Version 14."
		" Please install the HRMS app when upgrading to Version 14"
		" to continue using the HR and Payroll modules:\n"
		"https://github.com/mrinimitable/hrms",
		fg="yellow",
	)
