import mrinimitable


# accounts
class PartyFrozen(mrinimitable.ValidationError):
	pass


class InvalidAccountCurrency(mrinimitable.ValidationError):
	pass


class InvalidCurrency(mrinimitable.ValidationError):
	pass


class PartyDisabled(mrinimitable.ValidationError):
	pass


class InvalidAccountDimensionError(mrinimitable.ValidationError):
	pass


class MandatoryAccountDimensionError(mrinimitable.ValidationError):
	pass


class ReportingCurrencyExchangeNotFoundError(mrinimitable.ValidationError):
	pass
