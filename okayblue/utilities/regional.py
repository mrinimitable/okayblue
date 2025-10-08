from contextlib import contextmanager

import mrinimitable


@contextmanager
def temporary_flag(flag_name, value):
	flags = mrinimitable.local.flags
	flags[flag_name] = value
	try:
		yield
	finally:
		flags.pop(flag_name, None)
