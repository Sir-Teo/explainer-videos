"""The Works' music business (Part 41): a month's streaming pool shared out under two rules, where a subscription's dollar
goes, an artist's advance and its recoupment, a catalogue valued as an annuity, a concert's ticket, and the long tail of
artists.

A streaming service pays rights holders a share of its revenue.  Under the *pro-rata* rule every subscriber's money goes
into one pool, split by each artist's share of all streams; under the *user-centric* rule each subscriber's money is split
only among the artists that subscriber played.  Heavy listeners, and accounts that stream on a loop, move money under the
first rule and not under the second.  No manim.

    >>> p = Pool()
    >>> a, b = p.payouts("pro_rata"), p.payouts("user_centric")
    >>> b["jazz"] > a["jazz"] and b["farm"] < a["farm"]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

import numpy as np

ARTISTS = ("pop", "jazz", "sleep", "farm")


def _default_groups() -> dict:
    # name: (share of accounts, streams a month, mix over ARTISTS)
    return {"heavy": (0.200, 4000.0, (0.80, 0.00, 0.20, 0.0)),
            "casual": (0.550, 700.0, (0.85, 0.10, 0.05, 0.0)),
            "niche": (0.248, 300.0, (0.10, 0.90, 0.00, 0.0)),
            "loop": (0.002, 40000.0, (0.00, 0.00, 0.00, 1.0))}


@dataclass(frozen=True)
class Pool:
    """A month of a streaming service: accounts in groups, each paying ``price`` with ``rights`` of it paid out."""

    accounts: float = 1e6
    price: float = 11.0              # a month, before tax
    rights: float = 0.68             # share of revenue paid to rights holders (recordings and songs)
    groups: dict = field(default_factory=_default_groups)

    def with_(self, **kw) -> "Pool":
        return replace(self, **kw)

    def streams(self) -> dict:
        out = {a: 0.0 for a in ARTISTS}
        for share, n, mix in self.groups.values():
            for a, m in zip(ARTISTS, mix):
                out[a] += self.accounts * share * n * m
        return out

    def payouts(self, rule: str = "pro_rata") -> dict:
        money = self.accounts * self.price * self.rights
        if rule == "pro_rata":
            st = self.streams()
            tot = sum(st.values())
            return {a: money * st[a] / tot for a in ARTISTS}
        out = {a: 0.0 for a in ARTISTS}
        for share, n, mix in self.groups.values():
            for a, m in zip(ARTISTS, mix):
                out[a] += self.accounts * share * self.price * self.rights * m
        return out

    def per_stream(self) -> float:
        return self.accounts * self.price * self.rights / sum(self.streams().values())

    def by_group(self, rule: str = "pro_rata") -> dict:
        """Where each group's money ends up, by artist."""
        money = self.price * self.rights
        st = self.streams()
        tot = sum(st.values())
        out = {}
        for g, (share, n, mix) in self.groups.items():
            paid = self.accounts * share * money
            if rule == "pro_rata":
                # the group's money is spread like everyone's: by all streams
                out[g] = {a: paid * st[a] / tot for a in ARTISTS}
            else:
                out[g] = {a: paid * m for a, m in zip(ARTISTS, mix)}
        return out


def split(price: float = 11.0, service: float = 0.32, songs: float = 0.153, artist_royalty: float = 0.20,
          writer_share: float = 0.5) -> list:
    """Where a month's subscription goes: the service, the recording's owner and its artist, the song's publisher and
    its writers.  ``service`` is the service's gross margin; ``songs`` the share of revenue paid for the musical works."""
    rec = price * (1 - service - songs)
    pub = price * songs
    return [("the service", price * service), ("the label", rec * (1 - artist_royalty)), ("the artist", rec * artist_royalty),
            ("the publisher", pub * (1 - writer_share)), ("the songwriters", pub * writer_share)]


@dataclass(frozen=True)
class Deal:
    """A record deal: an advance and recording costs paid back only from the artist's royalty."""

    advance: float = 250e3
    recording: float = 150e3
    royalty: float = 0.20            # the artist's share of the label's receipts
    per_stream: float = 0.004        # the label's receipts per stream
    streams0: float = 150e6          # streams in the first year
    decay: float = 0.45              # yearly fall in streams after the first

    def path(self, years: int = 8) -> dict:
        owed = self.advance + self.recording
        label_in, artist_paid, owed_left, label_net = [], [], [], []
        cum_label = -owed
        for t in range(years):
            s = self.streams0 * (1 - self.decay) ** t
            rec = s * self.per_stream
            roy = rec * self.royalty
            applied = min(roy, owed)
            owed -= applied
            paid = roy - applied
            cum_label += rec - paid
            label_in.append(rec)
            artist_paid.append(paid)
            owed_left.append(owed)
            label_net.append(cum_label)
        return dict(receipts=label_in, artist=artist_paid, owed=owed_left, label_cum=label_net,
                    recouped=owed <= 0, artist_total=sum(artist_paid), label_total=cum_label)


@dataclass(frozen=True)
class Catalogue:
    """A catalogue's yearly net revenue: a fall after release towards a floor, then streaming growth."""

    revenue: float = 10e6            # this year's net revenue to the owner
    floor: float = 0.55              # share of today's revenue that never decays
    decay: float = 0.25              # yearly rate at which the rest decays
    growth: float = 0.04             # yearly growth of the whole market
    years: int = 40

    def flows(self) -> np.ndarray:
        t = np.arange(1, self.years + 1)
        return self.revenue * (self.floor + (1 - self.floor) * np.exp(-self.decay * t)) * (1 + self.growth) ** t

    def value(self, rate: float = 0.07) -> float:
        t = np.arange(1, self.years + 1)
        return float(np.sum(self.flows() / (1 + rate) ** t))

    def multiple(self, rate: float = 0.07) -> float:
        return self.value(rate) / self.revenue


def ticket(face: float = 120.0, fee: float = 0.22, venue: float = 0.15, promoter: float = 0.12, costs: float = 0.25) -> list:
    """Where a concert ticket goes: the fee on top, then the venue, the show's costs, the promoter and the artist."""
    fees = face * fee
    v = face * venue
    c = face * costs
    p = face * promoter
    return [("ticketing fees, on top", fees), ("the venue", v), ("the show's costs", c), ("the promoter", p),
            ("the artist", face - v - c - p)]


def long_tail(artists: int = 200_000, total: float = 1e9, exponent: float = 1.0) -> dict:
    """Payouts across artists when the k-th most played gets a share proportional to k^-exponent."""
    k = np.arange(1, artists + 1, dtype=float)
    w = k ** -exponent
    pay = total * w / w.sum()
    out = dict(pay=pay, top1=float(pay[: max(1, artists // 100)].sum() / total),
               top10=float(pay[: max(1, artists // 10)].sum() / total), median=float(np.median(pay)))
    for x in (1e6, 1e5, 1e4, 1e3):
        out[f"over_{int(x)}"] = int((pay >= x).sum())
    return out


def _check():
    p = Pool()
    assert abs(sum(p.payouts("pro_rata").values()) - sum(p.payouts("user_centric").values())) < 1e-3
    assert math.isfinite(Catalogue().multiple())
