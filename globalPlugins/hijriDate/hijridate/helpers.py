"""Helper methods for Hijri conversion."""


def jdn_to_ordinal(jdn: int) -> int:
    return jdn - 1721425


def ordinal_to_jdn(don: int) -> int:
    return don + 1721425


def jdn_to_rjd(jdn: int) -> int:
    return jdn - 2400000


def rjd_to_jdn(rjd: int) -> int:
    return rjd + 2400000
