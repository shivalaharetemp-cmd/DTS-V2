from datetime import datetime
from pydantic import BaseModel, Field

'''
identity: ObjectIdentity:Example:
Ledger
Voucher
StockItem
CostCentre
Godown
VoucherType
Group
Unit
'''


class ObjectIdentity(BaseModel):
    guid: str | None = None

    master_id: str | None = None

    alter_id: str | None = None

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )