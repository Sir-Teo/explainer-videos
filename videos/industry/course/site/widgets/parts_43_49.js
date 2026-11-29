// Interactives for Parts 43-49.
(function () {
  "use strict";
  var C = QB.C, W = QB.W;

  // ---- Part 43: grow a bank through a boom (the Works' Bank in explainer/industry/works/bank.py) ------------------------
  // A bank of 100 lends through a three-year boom at the growth you choose; each year's new loans carry a lifetime loss that
  // rises with growth above the normal 4%, arrive over six years by a fixed seasoning curve, and are multiplied by a
  // recession in years 5 and 6. Profits are taxed and mostly paid out while capital is above 10%; below the 4.5% minimum the
  // bank is closed and its owners collect nothing more.
  W.bankboom = function (el) {
    var B = { loans0: 60, securities: 30, cash: 10, equity0: 10, loanYield: 0.06, secYield: 0.035, policy: 0.04, cost: 0.022,
              fees: 0.008, loss0: 0.008, growth0: 0.04, boom: 3, recession: 4, tax: 0.21, years: 10, minimum: 0.045, buffer: 0.10 };
    var SEASONING = [0.02, 0.10, 0.23, 0.30, 0.22, 0.13];
    function vloss(g, v) { return B.loss0 * (1 + v.loose * Math.max(0, g - B.growth0) / 0.01); }
    function run(growth, v) {
      var loans = B.loans0, equity = B.equity0, vint = [], roe = [], cap = [], profit = [], failed = null;
      for (var k = 5; k >= 1; k--) vint.push([-k, B.loans0 * (B.growth0 + 0.15) / Math.pow(1 + B.growth0, k), vloss(B.growth0, v)]);
      for (var t = 0; t < B.years; t++) {
        var g = t < B.boom ? growth : (t < B.recession ? B.growth0 : (t < B.recession + 2 ? -0.02 : B.growth0));
        var fresh = loans * Math.max(g, 0) + loans * 0.15;
        vint.push([t, fresh, vloss(g, v)]);
        loans = loans * (1 + g);
        var assets = loans + B.securities + B.cash, deposits = assets - equity;
        var nii = loans * B.loanYield + B.securities * B.secYield + B.cash * B.policy - deposits * v.beta * B.policy;
        var loss = 0;
        vint.forEach(function (x) {
          var age = t - x[0];
          if (age >= 0 && age < SEASONING.length) {
            var f = (t >= B.recession && t < B.recession + 2) ? v.sev : 1;
            loss += x[1] * x[2] * SEASONING[age] * f;
          }
        });
        var pre = nii + assets * B.fees - assets * B.cost - loss;
        var p = pre > 0 ? pre * (1 - B.tax) : pre;
        var paid = equity / (loans + 0.2 * B.securities) >= B.buffer ? Math.max(p, 0) * v.payout : 0;
        equity += p - paid;
        var c = equity / (loans + 0.2 * B.securities);
        roe.push(p / Math.max(equity - p + paid, 1e-9)); cap.push(c); profit.push(p);
        if (failed === null && c < B.minimum) failed = t;
      }
      var kept = failed === null ? profit : profit.slice(0, failed + 1);
      var cum = kept.reduce(function (a, b) { return a + b; }, 0);
      return { roe: roe, cap: cap, profit: profit, failed: failed, cum: cum,
               boomRoe: (roe[0] + roe[1] + roe[2]) / 3, worstCap: Math.min.apply(null, cap) };
    }
    var GRID = [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30];
    QB.widget(el, {
      title: "Grow a bank through a boom",
      sub: "You run a bank of 100: 60 of loans, 30 of bonds, 10 of cash, paid for by 90 of deposits and 10 of your owners' money. For three years everyone wants to borrow. Choose how fast to grow the loan book. Faster growth means lending further down the line of applicants, and those loans go bad years later, when a recession arrives in year 5. Fall below the 4.5% minimum and the bank is closed.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "growth", label: "Loan growth in the boom", min: 0, max: 0.30, step: 0.01, value: 0.10, fmt: function (x) { return (100 * x).toFixed(0) + "% a year"; } },
        { k: "loose", label: "Extra losses per point of growth above 4%", min: 0.3, max: 1.0, step: 0.05, value: 0.6, fmt: function (x) { return "+" + (100 * x).toFixed(0) + "% of normal"; } },
        { k: "sev", label: "How much the recession multiplies losses", min: 1, max: 5, step: 0.25, value: 3, fmt: function (x) { return x.toFixed(2) + "x"; } },
        { k: "beta", label: "Share of the policy rate paid on deposits", min: 0.2, max: 0.7, step: 0.05, value: 0.4, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "payout", label: "Share of profit paid to owners", min: 0, max: 1, step: 0.05, value: 0.7, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v.growth, v), base = run(B.growth0, v), ys = [];
        for (var k = 1; k <= B.years; k++) ys.push(k);
        var cut = function (a) { return r.failed === null ? a : a.slice(0, r.failed + 1); };
        var rr = cut(r.roe).map(function (x) { return 100 * x; }), rb = base.roe.map(function (x) { return 100 * x; });
        var lo = Math.min(-5, Math.min.apply(null, rr.concat(rb))), hi = Math.max(25, Math.max.apply(null, rr.concat(rb)));
        var a = g[0].axes({ x: [1, B.years], y: [lo * 1.1, hi * 1.1], title: "Return on equity each year, % (yours red, a bank growing 4% grey)",
                            xfmt: function (x) { return "year " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        a.hline(0, { color: C.muted });
        a.line(ys, rb, { color: C.muted, width: 1.8 });
        a.line(ys.slice(0, rr.length), rr, { color: C.loss, width: 2.6 });
        var cc = cut(r.cap).map(function (x) { return 100 * x; }), cb = base.cap.map(function (x) { return 100 * x; });
        var b = g[1].axes({ x: [1, B.years], y: [0, Math.max(20, Math.max.apply(null, cc.concat(cb)) * 1.1)],
                            title: "Equity over risk-weighted assets, % (the dashed line is the 4.5% minimum)",
                            xfmt: function (x) { return "year " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.hline(100 * B.minimum, { color: C.loss, dash: [5, 4] });
        b.line(ys, cb, { color: C.muted, width: 1.8 });
        b.line(ys.slice(0, cc.length), cc, { color: C.gain, width: 2.6 });
        var best = null;
        GRID.forEach(function (x) { var q = run(x, v); if (best === null || q.cum > best[1]) best = [x, q.cum]; });
        s.r = r; s.best = best;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["return on equity in the boom", (100 * r.boomRoe).toFixed(1) + "%"],
                ["worst year's return on equity", (100 * Math.min.apply(null, r.failed === null ? r.roe : r.roe.slice(0, r.failed + 1))).toFixed(0) + "%"],
                ["lowest capital ratio", r.failed === null ? (100 * r.worstCap).toFixed(1) + "%" : "below 4.5%: closed in year " + (r.failed + 1)],
                ["ten years' profit to the owners", r.cum.toFixed(1) + " (of the bank's 100)"],
                ["the best growth on 0%, 5% ... 30%", (100 * s.best[0]).toFixed(0) + "% (" + s.best[1].toFixed(1) + ")"]];
      },
      note: "As in the film: growing 10% a year in the boom earns the most over ten years, about 19.4 units; 5% earns 19.2 and 20% earns 16.7. A bank growing 30% earns the best return on equity in the boom, about 20%, then loses 40% and 62% of its equity in the recession, falls below the 4.5% minimum in year 6 and is closed, leaving its owners 4.0 units behind. Every input is an assumption of the Works.",
    });
  };
})();
