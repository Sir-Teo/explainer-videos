"""The Works' league (Part 55): clubs in unequal markets choosing how much playing talent to buy, under the rules a
league's owners agree among themselves; and a stadium's promised spending against its net effect.  numpy and scipy only;
no manim.

**The league.**  Club ``i`` has a market worth ``markets[i]`` (US$ million a season of local revenue at a .500 record);
its local revenue is ``m (2w)^pull``, rising with its winning percentage ``w`` but ever more slowly (``pull`` below one).  A club's winning
percentage comes from its talent against every rival's: it beats club ``j`` with probability ``t_i / (t_i + t_j)``.
Talent costs ``price`` a unit.  The league's rules:

* ``tv``: national media money a season (US$ million, the whole league), a share ``tv_equal`` split equally and the
  rest by winning percentage;
* ``share``: the share of each club's local revenue paid into a pool split equally (gate and local revenue sharing);
* ``cap`` and ``floor``: the most and least a club may spend on talent (US$ million);
* ``relegation``: what a club loses (US$ million) if it finishes in the bottom ``drop`` places of an open league; the
  chance of that is a smooth function of its winning percentage;
* ``ops``: running costs, a share of what a club would take in at .500 (they do not change with winning);
* ``goal``: ``"profit"`` (owners maximize profit, as in the closed American leagues) or ``"wins"`` (owners spend every
  dollar they bring in, plus a subsidy ``patron`` of their own, as many European clubs do).

``League.solve`` finds the Nash equilibrium by best responses; ``League.report`` gives each club's talent, winning
percentage, revenue, payroll and profit, and the league's balance (the Noll-Scully ratio: the spread of winning
percentages over the spread pure luck would give in a season of ``games`` games).  ``League.seasons`` plays many
seasons with a rookie draft that hands the weakest clubs the first picks.

**Stadiums.**  ``stadium`` turns a promoter's gross spending figure into the net new spending an economist would count:
less what local fans would have spent in town anyway, less what leaks out (players' pay, the league's share).

    >>> lg = League.example()
    >>> a = lg.report(); b = lg.with_(share=0.4).report()
    >>> abs(a["noll_scully"] - b["noll_scully"]) < 0.05 and b["payroll"] < a["payroll"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np
from scipy.optimize import brentq, minimize_scalar


def win_pct(t: np.ndarray) -> np.ndarray:
    """Each club's expected winning percentage against every rival, from talents ``t``."""
    t = np.asarray(t, float)
    p = t[:, None] / (t[:, None] + t[None, :])
    np.fill_diagonal(p, 0.0)
    return p.sum(axis=1) / (len(t) - 1)


def markets(n: int = 30, median: float = 160.0, spread: float = 0.45) -> tuple:
    """``n`` market sizes (US$ million) at evenly spaced quantiles of a lognormal: a few big cities, many small ones."""
    from scipy.stats import norm
    q = norm.ppf((np.arange(n) + 0.5) / n)
    return tuple(float(round(median * np.exp(spread * z), 1)) for z in q[::-1])


@dataclass(frozen=True)
class League:
    markets: tuple = ()
    tv: float = 0.0              # national media money a season, the whole league (US$ million)
    tv_equal: float = 1.0        # share of it split equally; the rest by winning percentage
    share: float = 0.0           # share of local revenue pooled and split equally
    cap: float | None = None     # most a club may spend on talent (US$ million)
    floor: float = 0.0           # least a club must spend
    price: float = 1.0           # US$ million a unit of talent
    relegation: float = 0.0      # US$ million lost by a relegated club
    drop: int = 0                # places relegated
    goal: str = "profit"         # "profit" or "wins"
    patron: float = 0.0          # an owner's subsidy a season when the goal is wins (US$ million)
    games: int = 82              # games a club plays in a season
    other: float = 0.0           # other costs a club bears a season (US$ million)
    ops: float = 0.0             # running costs (stadium, staff, travel) as a share of a club's revenue at .500
    pull: float = 0.8            # how strongly local revenue follows winning (an elasticity)

    @classmethod
    def example(cls, **kw) -> "League":
        base = dict(markets=markets(), tv=30 * 100.0, tv_equal=1.0, price=1.0, ops=0.5)
        base.update(kw)
        return cls(**base)

    def with_(self, **kw) -> "League":
        return replace(self, **kw)

    # --- one club's accounts ------------------------------------------------------------------------------------
    def _drop_chance(self, w: np.ndarray) -> np.ndarray:
        if not self.drop:
            return np.zeros_like(w)
        n = len(self.markets)
        cut = (self.drop + 0.5) / n          # roughly the winning percentage of the last safe place
        cut = 0.5 - (0.5 - cut) * 0.55       # league tables compress: the bottom places sit nearer .5 than their rank
        return 1.0 / (1.0 + np.exp((w - cut) / 0.035))

    def accounts(self, t) -> dict:
        t = np.asarray(t, float)
        m = np.asarray(self.markets, float)
        n = len(m)
        w = win_pct(t)
        local = m * (2 * w) ** self.pull
        pooled = self.share * local.sum() / n
        tv = self.tv * (self.tv_equal / n + (1 - self.tv_equal) * w / w.sum())
        revenue = (1 - self.share) * local + pooled + tv
        payroll = self.price * t
        risk = self.relegation * self._drop_chance(w)
        profit = revenue - payroll - risk - self.other - self.ops * (m + self.tv / n)
        return {"w": w, "local": local, "tv": tv, "revenue": revenue, "payroll": payroll, "risk": risk, "profit": profit}

    def _bounds(self) -> tuple:
        lo = max(self.floor / self.price, 1e-3)
        hi = (self.cap / self.price) if self.cap is not None else 10 * max(self.markets) / self.price + self.tv / self.price
        return lo, max(hi, lo * 1.0001)

    def _best(self, i: int, t: np.ndarray) -> float:
        lo, hi = self._bounds()

        def profit(x):
            tt = t.copy()
            tt[i] = x
            return float(self.accounts(tt)["profit"][i])

        r = minimize_scalar(lambda x: -profit(x), bounds=(lo, hi), method="bounded", options={"xatol": 1e-4})
        x = float(r.x)
        if self.goal == "wins":
            # spend until the club's own money, plus the patron's, runs out
            def gap(y):
                return profit(y) + self.patron
            if gap(hi) >= 0:
                return hi
            if gap(x) <= 0:
                return x
            x = brentq(gap, x, hi, xtol=1e-4)
        return x

    def solve(self, iters: int = 200, tol: float = 1e-6) -> np.ndarray:
        """Talent at the Nash equilibrium, by repeated best responses."""
        m = np.asarray(self.markets, float)
        lo, hi = self._bounds()
        t = np.clip(self.pull * m / 2 / self.price, lo, hi)
        for _ in range(iters):
            old = t.copy()
            for i in range(len(t)):
                t[i] = 0.5 * t[i] + 0.5 * self._best(i, t)
            if np.max(np.abs(t - old)) < tol * max(1.0, float(np.max(t))):
                break
        return t

    def report(self) -> dict:
        t = self.solve()
        a = self.accounts(t)
        w = a["w"]
        luck = 0.5 / np.sqrt(self.games)
        rev = float(a["revenue"].sum())
        return {"talent": t, "w": w, "revenue": a["revenue"], "payroll_i": a["payroll"], "profit_i": a["profit"],
                "tv_i": a["tv"], "noll_scully": float(np.std(w) / luck), "payroll": float(a["payroll"].sum()),
                "revenue_total": rev, "profit": float(a["profit"].sum()), "players_share": float(a["payroll"].sum()) / rev,
                "spread": float(w.max() - w.min()), "losers": int((a["profit"] < -0.5).sum()),
                "big": {k: float(v[0]) for k, v in (("w", w), ("revenue", a["revenue"]), ("payroll", a["payroll"]), ("profit", a["profit"]))},
                "small": {k: float(v[-1]) for k, v in (("w", w), ("revenue", a["revenue"]), ("payroll", a["payroll"]), ("profit", a["profit"]))}}

    # --- seasons ---------------------------------------------------------------------------------------------------
    def seasons(self, n: int = 40, draft: bool = True, rookies: float = 0.25, seed: int = 55) -> dict:
        """Play ``n`` seasons.  Each club fields its equilibrium talent, except that a share ``rookies`` of the league's
        talent arrives each season as new players: with a draft the worst club last season picks first (rookie talent
        falls by rank), without one the rookies sign where the money is (in proportion to equilibrium talent).  Each pair
        of clubs meets equally often; a game is won with probability t_i / (t_i + t_j).  Returns champions, the share of
        titles won by the five biggest markets, distinct champions and the average Noll-Scully ratio."""
        rng = np.random.default_rng(seed)
        base = self.solve()
        k = len(base)
        pool = rookies * base.sum()
        weights = np.linspace(2.0, 0.0, k)            # first pick to last
        weights = weights / weights.sum()
        per_pair = max(1, round(self.games / (k - 1)))
        played = per_pair * (k - 1)
        last = np.argsort(-base)                      # last season's standings, best first, before any season
        champs, ns = [], []
        for _ in range(n):
            if draft:
                rook = np.zeros(k)
                rook[last[::-1]] = pool * weights      # worst club gets the biggest share
            else:
                rook = pool * base / base.sum()
            t = (1 - rookies) * base + rook
            p = t[:, None] / (t[:, None] + t[None, :])
            wins = np.zeros(k)
            iu = np.triu_indices(k, 1)
            g = rng.binomial(per_pair, p[iu])
            np.add.at(wins, iu[0], g)
            np.add.at(wins, iu[1], per_pair - g)
            pct = wins / played
            ns.append(np.std(pct) / (0.5 / np.sqrt(played)))
            order = np.argsort(-(pct + rng.uniform(0, 1e-9, k)))
            champs.append(int(order[0]))
            last = order
        champs = np.array(champs)
        return {"champions": champs.tolist(), "distinct": int(len(set(champs.tolist()))),
                "big5": float(np.mean(champs < 5)), "noll_scully": float(np.mean(ns)), "seasons": n}


def stadium(gross: float, local_share: float = 0.6, leak: float = 0.5, multiplier: float = 1.6) -> dict:
    """A promoter's economic-impact figure against the net new spending an economist would count.

    ``gross`` is the spending at and around the venue in a year (US$ million).  The promoter multiplies it by a
    ``multiplier``.  The economist first removes ``local_share``, the spending by local people who would otherwise have
    spent it in the same area on something else, then ``leak``, the part of what remains that leaves the area at once
    (players' and executives' pay, much of it spent elsewhere, and the league's share), and only then applies the
    multiplier."""
    claim = gross * multiplier
    new = gross * (1 - local_share)
    kept = new * (1 - leak)
    return {"gross": gross, "claim": claim, "new": new, "kept": kept, "net": kept * multiplier, "ratio": kept * multiplier / claim}


def annuity(cost: float, rate: float = 0.05, years: int = 30) -> float:
    """The level payment a year over ``years`` that repays ``cost`` at ``rate``."""
    return cost * rate / (1 - (1 + rate) ** -years)
