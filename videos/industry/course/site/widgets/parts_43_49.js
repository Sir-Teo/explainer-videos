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
  // ---- Part 44: bid for a block (the Works' Block in explainer/industry/works/dealer.py) ---------------------------------
  // A client sells a $500m block (three days of volume) for one price. You win if your discount beats the best rival's,
  // which is normal around the rivals' average with a one-point spread. Then you sell the block evenly at your chosen share of
  // each day's volume: impact costs 2% per unit of that share; the market moves 2% a day on what you still hold; and a seller
  // who knew bad news costs you a 4% fall spread over five days. Capital at risk (a 99% VaR) costs 15% a year while you hold.
  W.blockbid = function (el) {
    var B = { value: 500, daysVolume: 3, sigma: 0.02, rivalSd: 0.01, newsDays: 5, impact: 0.02, coc: 0.15, z: 2.326 };
    function phi(x) {   // standard normal CDF (Abramowitz-Stegun 7.1.26 on erf)
      var t = 1 / (1 + 0.3275911 * Math.abs(x) / Math.SQRT2), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t
              - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x / 2);
      return x >= 0 ? 0.5 * (1 + y) : 0.5 * (1 - y);
    }
    function m(x) { return (x < 0 ? "-$" : "$") + Math.abs(x).toFixed(1) + "m"; }
    function outcome(d, v) {
      var T = Math.max(1, Math.ceil(B.daysVolume / v.part - 1e-9));
      var nf = 0, ss = 0;
      for (var t = 1; t <= T; t++) { nf += Math.min(t, B.newsDays) / B.newsDays; ss += Math.pow(1 - (t - 1) / T, 2); }
      var news = v.news * nf / T, sdm = B.sigma * Math.sqrt(ss), impact = B.impact * v.part;
      var cap = B.z * sdm * B.coc * T / 250;
      var mu = d - impact - cap, mi = mu - news;
      var mean = (1 - v.inf) * mu + v.inf * mi;
      var sd = Math.sqrt(sdm * sdm + v.inf * (1 - v.inf) * news * news);
      var lose = (1 - v.inf) * phi(-mu / sdm) + v.inf * phi(-mi / sdm);
      var win = 1 - phi((d - v.rival) / B.rivalSd);
      return { T: T, win: win, mean: mean, sd: sd, sdm: sdm, mu: mu, mi: mi, lose: lose, exp: win * mean, cost: impact + v.inf * news + cap };
    }
    QB.widget(el, {
      title: "Bid for a block",
      sub: "A fund must sell $500 million of one company's shares today, three days of the stock's normal trading, and asks dealers for one price. Choose your discount and how fast you will sell the shares back. Bid too keenly and you win the blocks that lose money; bid too meanly and you never win. Some sellers know bad news.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "disc", label: "Your discount to today's price", min: 0.005, max: 0.06, step: 0.001, value: 0.029, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "part", label: "Share of each day's trading you sell", min: 0.05, max: 1, step: 0.05, value: 0.2, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "rival", label: "Rivals' average discount", min: 0.015, max: 0.05, step: 0.001, value: 0.03, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "inf", label: "Sellers who know bad news", min: 0, max: 0.5, step: 0.05, value: 0.3, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "news", label: "How far the price falls when they do", min: 0.02, max: 0.08, step: 0.005, value: 0.04, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
      ],
      draw: function (g, v, s) {
        var xs = [], ys = [], best = null;
        for (var d = 0.005; d <= 0.0651; d += 0.001) {
          var o = outcome(d, v);
          xs.push(100 * d); ys.push(o.exp * B.value);
          if (best === null || o.exp > best[1]) best = [d, o.exp];
        }
        var a = g[0].axes({ x: [0.5, 6.5], y: [Math.min(-1, Math.min.apply(null, ys)) * 1.1, Math.max(1, Math.max.apply(null, ys)) * 1.2],
                            title: "Expected profit per call, $m, by your discount (counting the calls you lose)",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return y.toFixed(0); } });
        a.hline(0, { color: C.muted });
        a.line(xs, ys, { color: C.gain, width: 2.4 });
        a.vline(100 * v.disc, { color: C.p, dash: [5, 4], width: 1.4 });
        var r = outcome(v.disc, v), px = [], pu = [], pi = [], hi = 0;
        for (var x = -0.2; x <= 0.2001; x += 0.005) {
          var fu = Math.exp(-0.5 * Math.pow((x - r.mu) / r.sdm, 2)) / (r.sdm * Math.sqrt(2 * Math.PI));
          var fi = Math.exp(-0.5 * Math.pow((x - r.mi) / r.sdm, 2)) / (r.sdm * Math.sqrt(2 * Math.PI));
          px.push(x * B.value); pu.push((1 - v.inf) * fu); pi.push(v.inf * fi); hi = Math.max(hi, (1 - v.inf) * fu, v.inf * fi);
        }
        var b = g[1].axes({ x: [-0.2 * B.value, 0.2 * B.value], y: [0, hi * 1.15],
                            title: "If you win: your profit, $m (grey: the seller knew nothing; red: the seller knew)",
                            xfmt: function (x) { return x.toFixed(0); }, yfmt: function () { return ""; } });
        b.vline(0, { color: C.muted });
        b.line(px, pu, { color: C.muted, width: 2.2 });
        b.line(px, pi, { color: C.loss, width: 2.2 });
        s.r = r; s.best = best;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["chance the client picks you", (100 * r.win).toFixed(0) + "%"],
                ["if you win: expected profit, and one standard deviation", m(r.mean * B.value) + ", ±$" + (r.sd * B.value).toFixed(0) + "m"],
                ["blocks won that lose money", (100 * r.lose).toFixed(0) + "%"],
                ["days to sell the block back; expected cost", r.T + " days; " + (100 * r.cost).toFixed(2) + "%"],
                ["expected profit per call; the best discount", m(r.exp * B.value) + "; " + (100 * s.best[0]).toFixed(1) + "% (" + m(s.best[1] * B.value) + ")"]];
      },
      note: "As in the film: with rivals at 3% on average, 30% of sellers knowing of a 4% fall and the block sold at 20% of each day's trading over 15 days, the best discount is about 2.9%. It wins about 54% of the calls and expects about $6.8m when it wins, give or take $25m; about 39% of the blocks won lose money; and it expects about $3.7m a call. A 1% discount wins almost every block and loses money on average. Every input is an assumption of the Works.",
    });
  };
})();
