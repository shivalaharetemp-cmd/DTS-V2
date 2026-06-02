from enum import Enum


class IdentityType(str, Enum):
    GUID = "GUID"
    MASTER_ID = "MASTER_ID"
    ALTER_ID = "ALTER_ID"