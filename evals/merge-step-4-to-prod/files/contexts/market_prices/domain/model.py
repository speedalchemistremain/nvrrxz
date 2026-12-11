# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PricePoint:
    zone: str
    period_start_utc: datetime
    kind: str            # day_ahead_price_eur_per_mwh | imbalance_price_eur_per_mwh
    value: float | None
