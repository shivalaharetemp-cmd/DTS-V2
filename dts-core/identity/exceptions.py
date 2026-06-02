class IdentityError(Exception):
    pass


class InvalidGUIDError(IdentityError):
    pass


class InvalidMasterIDError(IdentityError):
    pass


class InvalidAlterIDError(IdentityError):
    pass