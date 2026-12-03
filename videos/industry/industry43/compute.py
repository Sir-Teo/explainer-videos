"""Every number in Part 43 of *Industry, Built* ("Banks"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry43.compute        # prints the film's numbers; writes .cache/industry43/computed.json

Items:
    hook        Silicon Valley Bank's last days; Bagehot
    run         the Run it bank: loan growth in a boom and the losses that follow (the Works)
    sheet       the banking system's balance sheet (FDIC, Federal Reserve) and JPMorgan's
    spread      interest earned and paid; the deposit franchise; the Works' margin by policy rate
    credit      charge-offs and delinquencies through the cycle; provisions
    roe         return on equity taken apart, for all insured banks and for JPMorgan
    traffic     the intermission's series: the number of banks, deposits and loans, the policy rate
    rates       what rising rates did to a book of bonds; Silicon Valley Bank's securities
    capital     capital rules and ratios
    create      how a loan makes a deposit: deposits against currency and reserves (Federal Reserve)
    fees        payments and fees, the other half of a bank's income (FDIC, JPMorgan, Fedwire)
    net         the safety net: failures by year, deposit insurance, the fund, the stress test (FDIC, Federal Reserve)
    world       banking systems compared: bank credit's share (BIS), state ownership, negative rates, India, staff
    landscape   the largest banks of five regions by assets and return on assets, in dollars at H.10 rates
    called      Silicon Valley Bank's interest-rate forecasts; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.economics.agora import bank as agora_bank
from explainer.industry.data.fetch import read
from explainer.industry.register import get, span
from explainer.industry.works import bank

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry43"

NAMES = {"JPM": ("JPMorgan Chase", "universal"), "BAC": ("Bank of America", "universal"), "WFC": ("Wells Fargo", "universal"),
         "C": ("Citigroup", "universal"), "USB": ("U.S. Bancorp", "regional"), "PNC": ("PNC", "regional"), "TFC": ("Truist", "regional"),
         "COF": ("Capital One", "cards"), "ALLY": ("Ally", "cards"), "FITB": ("Fifth Third", "regional"), "KEY": ("KeyCorp", "regional"),
         "RF": ("Regions", "regional"), "MTB": ("M&T", "regional"), "HBAN": ("Huntington", "regional"), "CFG": ("Citizens", "regional"),
         "HSBC": ("HSBC", "foreign"), "UBS": ("UBS", "foreign")}

# The landscape: the largest banks of five regions.  (ticker or Register prefix, name, region, currency, fiscal year end)
# Figures from the Filing Room's SEC extract where its company facts carry the latest year, otherwise Register rows from the
# banks' own annual reports and Forms 20-F.
WORLD = [("JPM", "JPMorgan Chase", "america", "USD", "dec"), ("BAC", "Bank of America", "america", "USD", "dec"),
         ("C", "Citigroup", "america", "USD", "dec"), ("WFC", "Wells Fargo", "america", "USD", "dec"),
         ("cn43.icbc", "ICBC", "china", "CNY", "dec"), ("cn43.abc", "Agricultural Bank", "china", "CNY", "dec"),
         ("cn43.ccb", "China Construction Bank", "china", "CNY", "dec"), ("cn43.boc", "Bank of China", "china", "CNY", "dec"),
         ("HSBC", "HSBC", "europe", "USD", "dec"), ("eu43.bnp", "BNP Paribas", "europe", "EUR", "dec"),
         ("SAN", "Santander", "europe", "EUR", "dec"), ("BCS", "Barclays", "europe", "GBP", "dec"),
         ("UBS", "UBS", "europe", "USD", "dec"), ("ING", "ING", "europe", "EUR", "dec"),
         ("MUFG", "MUFG", "japan", "JPY", "mar"), ("jp43.smfg", "SMFG", "japan", "JPY", "mar"),
         ("MFG", "Mizuho", "japan", "JPY", "mar"), ("kr43.kb", "KB Financial", "korea", "KRW", "dec"),
         ("kr43.shg", "Shinhan", "korea", "KRW", "dec"), ("kr43.wf", "Woori", "korea", "KRW", "dec"),
         ("in43.sbi", "State Bank of India", "india", "INR", "mar"), ("in43.hdb", "HDFC Bank", "india", "INR", "mar"),
         ("in43.ibn", "ICICI Bank", "india", "INR", "mar")]
# local currency per dollar on the balance-sheet date (Register, H.10) and the H.10 monthly series for the year's average
FX_END = {"CNY": "fx43.cny", "JPY": "fx43.jpy", "KRW": "fx43.krw", "INR": "fx43.inr", "EUR": "fx43.eur", "GBP": "fx43.gbp"}
FX_AVG = {"CNY": ("EXCHUS", False), "JPY": ("EXJPUS", False), "KRW": ("EXKOUS", False), "INR": ("EXINUS", False),
          "EUR": ("EXUSEU", True), "GBP": ("EXUSUK", True)}   # True: quoted in dollars per unit


def _q(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _q(read("fred_banks"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_banks"):
        if r.get("assets"):
            sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    svb_hist = {y: sec["SIVB"][y]["assets"] for y in sorted(sec["SIVB"]) if y >= 2015}
    R["hook"] = dict(svb_hist=svb_hist, assets=get("fr43.assets"), outflow=get("fr43.outflow"), expected=get("fr43.expected"),
                     uninsured=get("fr43.uninsured"), sale=get("fr43.sale"))

    # Run it
    B = bank.Bank(looseness=get("wk43.looseness"), severity=get("wk43.severity"), beta=get("wk43.beta"))
    grid = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]
    runs = {g: B.run(g) for g in grid}
    best = max(runs, key=lambda g: runs[g]["cum_profit"])
    R["run"] = dict(bank=dict(loans0=B.loans0, securities=B.securities, cash=B.cash, equity0=B.equity0, loan_yield=B.loan_yield,
                              policy=B.policy, beta=B.beta, cost=B.cost, fees=B.fees, loss0=B.loss0, growth0=B.growth0, boom=B.boom,
                              recession=B.recession, severity=B.severity, payout=B.payout, years=B.years, minimum=B.minimum,
                              buffer=B.buffer),
                    runs=runs, best=best, choice=get("wk43.growth"), seasoning=list(bank.SEASONING),
                    vintage={g: B.vintage_loss(g) for g in grid})

    # the balance sheet
    last = max(f["QBPBSTAS"])
    R["sheet"] = dict(assets=f["QBPBSTAS"][last] / 1e6, equity=f["QBPBSTLKTEQK"][last] / 1e6, when=last,
                      deposits=f["DPSACBM027SBOG"][max(f["DPSACBM027SBOG"])] / 1e3, loans=f["LOANS"][max(f["LOANS"])] / 1e3,
                      inst={k: v for k, v in f["QBPBSNUMINST"].items()}, inst0=f["QBPBSNUMINST"][min(f["QBPBSNUMINST"])],
                      inst_last=f["QBPBSNUMINST"][last], jpm_dep=get("jp43.deposits"), jpm_ltd=get("jp43.ltd"))

    # the spread
    qs = sorted(f["QBPQYTIY"])
    nim = {}
    for k in qs:
        if k in f["QBPBSTAS"]:
            nim[k] = 100 * 4 * f["QBPQYNTIY"][k] / f["QBPBSTAS"][k]
    ff = {k: v for k, v in f["FEDFUNDS"].items() if k >= 2021}
    sv = {k: v for k, v in f["SNDR"].items()}
    R["spread"] = dict(nim=nim, ff=ff, sav=sv, ty=f["QBPQYTIY"], tx=f["QBPQYTIEX"],
                       margin={p: 100 * bank.margin(p / 100, beta=get("wk43.beta")) for p in (0, 1, 2, 3, 4, 5)},
                       margin_hi={p: 100 * bank.margin(p / 100, beta=span("wk43.beta")[1]) for p in (0, 1, 2, 3, 4, 5)},
                       jpm_rate=get("jp43.dep_rate"), jpm_rate24=get("jp43.dep_rate24"), nii=get("jp43.nii"),
                       ff_avg25=float(np.mean([v for k, v in f["FEDFUNDS"].items() if 2025 <= k < 2026])),
                       ff_avg24=float(np.mean([v for k, v in f["FEDFUNDS"].items() if 2024 <= k < 2025])))
    R["spread"]["beta_jpm"] = agora_bank.deposit_beta(0.0, R["spread"]["ff_avg25"], 0.0, get("jp43.dep_rate"))

    # credit
    R["credit"] = dict(co=f["CORALACBN"], dq=f["DRALACBN"], prov={k: 4 * v / 1e3 for k, v in f["QBPQYLNLOSS"].items()},
                       co_peak=max(f["CORALACBN"].values()), co_peak_t=max(f["CORALACBN"], key=f["CORALACBN"].get),
                       co_last=f["CORALACBN"][max(f["CORALACBN"])], nco=get("jp43.nco"), nco_rate=get("jp43.nco_rate"),
                       card=get("jp43.card_nco"), provision=get("jp43.provision"))

    # ROE taken apart: the latest four quarters for all insured banks
    l4 = sorted(f["QBPQYNTIY"])[-4:]
    s4 = lambda key: sum(f[key][k] for k in l4) / 1e3  # noqa: E731
    assets = float(np.mean([f["QBPBSTAS"][k] for k in l4])) / 1e6
    equity = float(np.mean([f["QBPBSTLKTEQK"][k] for k in l4])) / 1e6
    parts = dict(nii=s4("QBPQYNTIY"), fees=s4("QBPQYTNIY"), costs=s4("QBPQYTNIEX"), provisions=s4("QBPQYLNLOSS"), net=s4("QBPQYNTYBKNI"))
    parts["other"] = parts["nii"] + parts["fees"] - parts["costs"] - parts["provisions"] - parts["net"]
    R["roe"] = dict(parts=parts, assets=assets, equity=equity, roa=100 * parts["net"] / (assets * 1e3), roe=100 * parts["net"] / (equity * 1e3),
                    leverage=assets / equity, quarters=l4, jpm_roe=get("jp43.roe"), jpm_roa=get("jp43.roa"), jpm_overhead=get("jp43.overhead"),
                    jpm_rotce=get("jp43.rotce"))
    ni = f["QBPQYNTYBKNI"]
    R["roe"]["ni_year"] = {y: sum(v for k, v in ni.items() if int(k) == y) / 1e3 for y in range(2012, 2026)}

    # the intermission
    R["traffic"] = dict(inst=f["QBPBSNUMINST"], ff=f["FEDFUNDS"], dep={k: v / 1e3 for k, v in f["DPSACBM027SBOG"].items()},
                        loans={k: v / 1e3 for k, v in f["LOANS"].items() if k >= 1973})

    # rates and SVB
    cpn = get("wk43.duration_coupon")
    R["rates"] = dict(coupon=cpn, prices={y: bank.bond_value(cpn, 10, y / 100) for y in (1.5, 2.5, 3.5, 4.5, 5.5)},
                      loss=agora_bank.bond_loss(cpn, 10, cpn, 0.045), htm=get("sv43.htm"), htm_loss=get("sv43.htm_loss"),
                      htm_loss21=get("sv43.htm_loss21"), equity=get("sv43.equity"), deposits=get("sv43.deposits"),
                      gs10={k: v for k, v in f["GS10"].items() if k >= 2019}, uninsured=get("fr43.uninsured"),
                      duration=get("fr43.htm_duration"))
    R["runs"] = dict(queue=bank.run_queue(cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale")),
                     insured=bank.run_queue(cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale"), insured=1.0),
                     calm=bank.run_queue(cash=get("wk43.cash"), fire_sale=0.0),
                     share=get("fr43.run_share"), wachovia=get("fr43.wachovia"), wachovia_days=get("fr43.wachovia_days"),
                     wamu=get("fr43.wamu"), wamu_days=get("fr43.wamu_days"), outflow=get("fr43.outflow"), expected=get("fr43.expected"),
                     uninsured=get("fr43.uninsured"), cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale"))

    # capital
    R["capital"] = dict(cet1=get("jp43.cet1"), req=get("jp43.cet1_req"), minimum=get("jp43.cet1_min"), svb=get("fr43.cet1"),
                        roa=get("jp43.roa"), roe=get("jp43.roe"), capital=get("jp43.cet1_capital"), rwa=get("jp43.rwa"),
                        excess=get("jp43.cet1_capital") - get("jp43.cet1_req") / 100 * get("jp43.rwa"), aoci=get("fr43.aoci"))

    # how a loan makes a deposit: money in America is mostly deposits
    dep = {k: v / 1e3 for k, v in f["DPSACBM027SBOG"].items()}
    cur = {k: v / 1e3 for k, v in f["MBCURRCIR"].items() if k >= min(dep)}
    res = {k: v / 1e3 for k, v in f["TOTRESNS"].items() if k >= min(dep)}
    t_dep, t_cur, t_res = max(dep), max(cur), max(res)
    R["create"] = dict(dep=dep, cur=cur, res=res, dep_last=dep[t_dep], cur_last=cur[t_cur], res_last=res[t_res], t_dep=t_dep,
                       t_cur=t_cur, loans_last=f["LOANS"][max(f["LOANS"])] / 1e3, ratio=dep[t_dep] / cur[t_cur],
                       dep_share=100 * dep[t_dep] / (dep[t_dep] + cur[t_cur]), reserve_req=get("fr43.reserve_zero"),
                       example=get("wk43.example"), quote=get("boe43.quote"))

    # payments and fees: the other half
    nii_y = {y: sum(v for k, v in f["QBPQYNTIY"].items() if int(k) == y) for y in range(1985, 2026)}
    fee_y = {y: sum(v for k, v in f["QBPQYTNIY"].items() if int(k) == y) for y in range(1985, 2026)}
    share = {y: 100 * fee_y[y] / (fee_y[y] + nii_y[y]) for y in nii_y if fee_y[y] + nii_y[y] > 0}
    lines = dict(asset_management=get("jp43.fee_am"), investment_banking=get("jp43.fee_ib"), lending_and_deposits=get("jp43.fee_lending"),
                 commissions=get("jp43.fee_comm"), cards=get("jp43.fee_card"))
    R["fees"] = dict(share=share, share_last=share[max(share)], share_peak=max(share.values()), share_peak_y=max(share, key=share.get),
                     share0=share[min(share)], y0=min(share), y1=max(share), fees_last=fee_y[max(share)] / 1e3,
                     nii_last=nii_y[max(share)] / 1e3, jpm_nii=get("jp43.nii"), jpm_nonint=get("jp43.nonint"),
                     jpm_rev=get("jp43.revenue"), jpm_lines=lines, jpm_other=get("jp43.nonint") - sum(lines.values()),
                     fw_value=get("fw43.value"), fw_daily=get("fw43.daily"), fw_count=get("fw43.count"),
                     fw_days=dep[t_dep] / get("fw43.daily"))

    # the safety net
    fail = {r["year"]: r for r in read("fdic_failures")}
    hist = collections.defaultdict(dict)
    for r in read("fdic_hist"):
        hist[r["type"]][r["year"]] = r
    peak_y = max(fail, key=lambda y: fail[y]["failures"])
    R["net"] = dict(fail={y: r["failures"] for y, r in fail.items()}, fail_assets={y: r["assets"] / 1e6 for y, r in fail.items()},
                    fail_cost={y: r["cost"] / 1e6 for y, r in fail.items()}, peak_y=peak_y, peak=fail[peak_y]["failures"],
                    total=sum(r["failures"] for r in fail.values()),
                    s_and_l=sum(fail[y]["failures"] for y in range(1984, 1993) if y in fail),
                    crisis=sum(fail[y]["failures"] for y in range(2008, 2013) if y in fail),
                    thirties=float(np.mean([fail[y]["failures"] for y in range(1934, 1942) if y in fail])),
                    y23=fail.get(2023, {}).get("failures", 0), y23_assets=fail.get(2023, {}).get("assets", 0) / 1e6,
                    y26=fail.get(2026, {}).get("failures", 0), last_y=max(fail),
                    limit=get("fd43.limit"), limit1934=get("fd43.limit1934"), limit1980=get("fd43.limit1980"), dif=get("fd43.dif"),
                    ratio=get("fd43.ratio"), problem=get("fd43.problem"), assess_q=get("fd43.assess_q"),
                    special=get("fd43.special"), special_orgs=get("fd43.special_orgs"), special_bp=get("fd43.special_bp"),
                    st_banks=get("st43.banks"), st_losses=get("st43.losses"), st_start=get("st43.cet1_start"),
                    st_min=get("st43.cet1_min"), uninsured=get("fr43.uninsured"), banks_1934=hist["CB"][1934]["institutions"])

    # banking systems compared
    bis = collections.defaultdict(dict)
    for r in read("bis_credit"):
        bis[(r["economy"], r["lenders"])][r["quarter"]] = r["pct_gdp"]
    econ = {"US": "America", "XM": "euro area", "GB": "Britain", "JP": "Japan", "KR": "Korea", "IN": "India", "CN": "China"}
    q_last = max(bis[("US", "B")])
    bank_share = {econ[e]: 100 * bis[(e, "B")][q_last] / bis[(e, "A")][q_last] for e in econ
                  if q_last in bis[(e, "B")] and q_last in bis[(e, "A")]}
    groups = {"america": ("JPM", "BAC", "C", "WFC"), "europe": ("HSBC", "SAN", "BCS", "ING", "UBS"), "japan": ("MUFG", "MFG")}
    roa_y: dict = {}
    for g, tks in groups.items():
        by = collections.defaultdict(list)
        for tk in tks:
            for y, r in sec[tk].items():
                fy = y - 1 if str(r["year_end"])[5:7] == "03" else y   # Japan's year to March is mostly the calendar year before
                if r.get("profit") is not None and 2014 <= fy <= 2025:
                    by[fy].append(100 * r["profit"] / r["assets"])
        roa_y[g] = {y: float(np.mean(v)) for y, v in sorted(by.items()) if len(v) == len(tks)}
    usd_cny = float(np.mean([v for k, v in f["EXCHUS"].items() if 2025 <= k < 2026]))
    st_hist = {y: hist["CB"][y] for y in hist["CB"]}
    br_peak_y = max(st_hist, key=lambda y: st_hist[y]["branches"] or 0)
    R["world"] = dict(bank_share=bank_share, quarter=q_last, roa_y=roa_y,
                      china_state={n: get(f"cn43.{k}_state") for n, k in (("ICBC", "icbc"), ("China Construction Bank", "ccb"),
                                                                          ("Agricultural Bank", "abc"), ("Bank of China", "boc"))},
                      icbc_nim=get("cn43.icbc_nim"), icbc_nim21=get("cn43.icbc_nim21"), icbc_roa=get("cn43.icbc_roa"),
                      icbc_roa21=get("cn43.icbc_roa21"), inject=get("cn43.ccb_inject") + get("cn43.boc_inject"),
                      inject_usd=(get("cn43.ccb_inject") + get("cn43.boc_inject")) / usd_cny,
                      boj_neg=get("boj43.neg"), boj_end=get("boj43.end"), boj_rate=get("boj43.rate"), ecb_neg=get("ecb43.neg"),
                      ecb_rate=get("ecb43.rate"), sbi_gov=get("in43.sbi_gov"), sbi_roa=get("in43.sbi_roa"),
                      sbi_roa22=get("in43.sbi_roa22"), sbi_npa=get("in43.sbi_npa"), sbi_npa21=get("in43.sbi_npa21"),
                      sbi_branches=get("in43.sbi_branches"), icbc_staff=get("cn43.icbc_staff"), abc_staff=get("cn43.abc_staff"),
                      icbc_outlets=get("cn43.icbc_outlets"), jpm_staff=get("jp43.staff"),
                      us_branches={y: r["branches"] for y, r in st_hist.items() if r["branches"]},
                      us_staff={y: r["employees"] for y, r in st_hist.items() if r["employees"]},
                      us_banks={y: r["institutions"] for y, r in st_hist.items()}, br_peak_y=br_peak_y,
                      br_peak=st_hist[br_peak_y]["branches"], br_last=st_hist[max(st_hist)]["branches"],
                      staff_last=st_hist[max(st_hist)]["employees"], banks_last=st_hist[max(st_hist)]["institutions"],
                      hist_last=max(st_hist))

    # landscape: the largest banks of five regions, in dollars at the Federal Reserve's H.10 rates (assets at the rate on the
    # balance-sheet date, profits at the fiscal year's average of monthly rates); return on assets in each bank's own currency
    def avg_rate(cur: str, fye: str) -> float:
        series, inverse = FX_AVG[cur]
        lo, hi = (2025.0, 2025.95) if fye == "dec" else (2025.25, 2026.2)
        v = float(np.mean([x for k, x in f[series].items() if lo - 1e-6 <= k <= hi]))
        return 1 / v if inverse else v

    comp = []
    for key, nm, region, cur, fye in WORLD:
        if "." in key:                       # Register rows: billions (or millions for China) of local currency
            scale = 1e3 if region == "china" else 1.0
            a_loc, p_loc = get(key + "_assets") / scale, get(key + "_profit") / scale
            fy = 2025 if fye == "dec" else 2026
        else:
            yy = max(sec[key])
            a_loc, p_loc, fy = sec[key][yy]["assets"], sec[key][yy]["profit"], yy
        if cur == "USD":
            a_usd, p_usd = a_loc, p_loc
        else:
            end = get(FX_END[cur])
            a_usd = a_loc * end if cur in ("EUR", "GBP") else a_loc / end
            p_usd = p_loc / avg_rate(cur, fye)
        comp.append(dict(name=nm, region=region, group=region, currency=cur, assets=a_usd, profit=p_usd, roa=p_loc / a_loc, fy=fy,
                         assets_local=a_loc, profit_local=p_loc, year_end="31 March" if fye == "mar" else "31 December"))
    comp.sort(key=lambda c: -c["assets"])
    regions = {}
    for c in comp:
        g = regions.setdefault(c["region"], dict(assets=0.0, profit=0.0, n=0))
        g["assets"] += c["assets"]
        g["profit"] += c["profit"]
        g["n"] += 1
    for g in regions.values():
        g["roa"] = g["profit"] / g["assets"]
    america = []
    for tk, (nm, grp) in NAMES.items():
        if tk in sec and grp != "foreign":
            yy = max(sec[tk])
            america.append(dict(name=nm, group=grp, assets=sec[tk][yy]["assets"], roa=sec[tk][yy]["profit"] / sec[tk][yy]["assets"]))
    R["landscape"] = dict(companies=comp, regions=regions, america=america,
                          fx={c: get(k) for c, k in FX_END.items()},
                          fx_avg={c: avg_rate(c, "dec") for c in ("CNY", "KRW", "EUR", "GBP")} | {c + "_fy": avg_rate(c, "mar")
                                                                                                  for c in ("JPY", "INR")})

    # Called it?
    est26 = sum(v for k, v in ni.items() if int(k) == 2026) / 1e3
    ytd25 = sum(v for k, v in ni.items() if int(k) == 2025 and k - 2025 < 0.7) / 1e3
    ffm = f["FEDFUNDS"]
    rise22 = ffm[min(ffm, key=lambda k: abs(k - (2022 + 11 / 12)))] - ffm[min(ffm, key=lambda k: abs(k - (2021 + 11 / 12)))]
    R["called"] = dict(rise22=rise22, nii200=get("sv43.nii200"), nii200_21=get("sv43.nii200_21"), ni25=R["roe"]["ni_year"][2025], ytd26=est26, ytd25=ytd25,
                       q3=ni[max(ni)] / 1e3, target=350.0, prob=0.55, est26=est26 + ni[max(ni)] / 1e3)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    for g, r in U["runs"].items():
        print(" run", g, [round(100 * x, 1) for x in r["roe"]], [round(100 * x, 1) for x in r["capital"]], r["failed_at"], round(r["cum_profit"], 1))
    print(" best", U["best"], {g: round(100 * v, 2) for g, v in U["vintage"].items()})
    S = R["sheet"]
    print("sheet", {k: (round(v, 1) if isinstance(v, float) else v) for k, v in S.items() if k != "inst"})
    Sp = R["spread"]
    print("spread nim last", round(Sp["nim"][max(Sp["nim"])], 2), "min", round(min(Sp["nim"].values()), 2), "ff avg25", round(Sp["ff_avg25"], 2),
          "beta jpm", Sp["beta_jpm"], "margin", {k: round(v, 2) for k, v in Sp["margin"].items()})
    C = R["credit"]
    print("credit peak", C["co_peak"], C["co_peak_t"], "last", C["co_last"])
    Ro = R["roe"]
    print("roe", {k: round(v, 1) for k, v in Ro["parts"].items()}, round(Ro["assets"], 1), round(Ro["equity"], 1), round(Ro["roa"], 2), round(Ro["roe"], 1),
          round(Ro["leverage"], 1), {y: round(v, 1) for y, v in Ro["ni_year"].items()})
    Ra = R["rates"]
    print("rates", {k: round(v, 1) for k, v in Ra["prices"].items()}, Ra["loss"])
    print("runs", [round(x, 2) for x in R["runs"]["queue"]])
    print("landscape", [(c["name"], c["region"], round(c["assets"], 0), round(c["profit"], 1), round(100 * c["roa"], 2)) for c in R["landscape"]["companies"]])
    print(" regions", {k: (round(v["assets"]), round(v["profit"], 1), round(100 * v["roa"], 2)) for k, v in R["landscape"]["regions"].items()})
    print(" fx", R["landscape"]["fx"], {k: round(v, 3) for k, v in R["landscape"]["fx_avg"].items()})
    print("create", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in R["create"].items() if not isinstance(v, dict)})
    print("fees", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in R["fees"].items() if k != "share"})
    print("net", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in R["net"].items() if not isinstance(v, dict)})
    W = R["world"]
    print("world", {k: round(v, 1) for k, v in W["bank_share"].items()}, W["quarter"], {g: {y: round(v, 2) for y, v in d.items()} for g, d in W["roa_y"].items()})
    print(" world", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in W.items() if not isinstance(v, dict)})
    print("called", R["called"])


if __name__ == "__main__":
    main()
