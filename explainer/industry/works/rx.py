"""The Works' drug channel (Part 51): one pack of a brand-name drug from its maker to the patient, with the money that flows
back.  No manim.

The maker sets a list price (wholesale acquisition cost) and sells to a wholesaler at a small discount for prompt payment;
the wholesaler sells to a pharmacy at about list; the pharmacy is reimbursed by the plan and the patient at a little above
list plus a dispensing fee.  The patient pays a coinsurance share of that list-based price.  Then the maker pays a rebate,
a share of list, to the benefit manager, which keeps part and passes the rest to the plan.  ``pack`` gives every party's
money for one pack; ``same_net`` holds the maker's net price fixed and raises the rebate (and so the list price) to show who
gains from a high list price; ``spread`` is the margin a benefit manager can keep on a generic by charging the plan more
than it pays the pharmacy.

    >>> low, high = same_net(100.0, 0.0), same_net(100.0, 0.6)
    >>> high["list"] > low["list"] and high["patient"] > low["patient"] and high["pbm"] > low["pbm"]
    True
"""

from __future__ import annotations


def pack(list_price: float = 300.0, rebate: float = 0.5, pbm_keep: float = 0.10, prompt_pay: float = 0.02,
         pharmacy_buy: float = 0.005, pharmacy_markup: float = 0.02, dispensing_fee: float = 2.0, coinsurance: float = 0.25,
         admin_fee: float = 3.0) -> dict:
    """Every party's money for one pack.  ``rebate``: the maker's rebate as a share of list; ``pbm_keep``: the share of it the
    benefit manager keeps; ``admin_fee``: what the plan pays the benefit manager per claim."""
    L = list_price
    maker_gross = L * (1 - prompt_pay)                  # wholesaler pays the maker
    pharmacy_cost = L * (1 - pharmacy_buy)              # pharmacy pays the wholesaler
    reimb = L * (1 + pharmacy_markup) + dispensing_fee  # what the pharmacy is paid in all
    patient = coinsurance * reimb
    plan_gross = reimb - patient
    reb = rebate * L
    pbm = pbm_keep * reb + admin_fee
    plan_net = plan_gross - (1 - pbm_keep) * reb + admin_fee
    return {"list": L, "maker_gross": maker_gross, "maker_net": maker_gross - reb, "rebate": reb,
            "wholesaler": pharmacy_cost - maker_gross, "pharmacy": reimb - pharmacy_cost, "patient": patient,
            "plan_gross": plan_gross, "plan_net": plan_net, "pbm": pbm,
            "total_paid": patient + plan_net}


def same_net(net: float = 100.0, rebate: float = 0.5, **kw) -> dict:
    """The list price that leaves the maker ``net`` after a rebate of ``rebate`` of list, and the pack at that price."""
    prompt_pay = kw.get("prompt_pay", 0.02)
    L = net / (1 - prompt_pay - rebate)
    return pack(L, rebate, **kw)


def spread(plan_price: float = 40.0, pharmacy_paid: float = 12.0, cost: float = 8.0) -> dict:
    """A generic prescription: the plan pays the benefit manager ``plan_price``, which pays the pharmacy ``pharmacy_paid``
    for a drug that cost the pharmacy ``cost``.  The spread is what the benefit manager keeps."""
    return {"spread": plan_price - pharmacy_paid, "pharmacy": pharmacy_paid - cost, "markup_on_cost": plan_price / cost - 1}
