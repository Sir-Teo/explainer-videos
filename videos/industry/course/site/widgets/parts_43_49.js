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
  // ---- Part 45: hold your price through the cycle (the Works' Cycle in explainer/industry/works/insurer.py) ---------------
  // The market's price against an adequate price runs 1.00, 0.92, 0.86, 0.82 (a catastrophe adds 20 points of claims), 0.95,
  // then a hard market 1.10, 1.18, 1.18, 1.12, 1.06. Claims cost 72 cents per adequate dollar and grow with inflation. You keep
  // a share of the gap between the market's price and an adequate one in the soft years; your book shrinks 1.5% per 1% you are
  // dearer, and grows in a hard market by twice the market's excess over adequate, as long as premiums stay within three
  // times capital. Dearer books lose their better risks: claims rise 0.3% per 1% dearer. Float earns 4% on a year's premium.
  W.softmarket = function (el) {
    var MKT = [1.00, 0.92, 0.86, 0.82, 0.95, 1.10, 1.18, 1.18, 1.12, 1.06], CAT_YEAR = 3;
    var B = { loss0: 0.72, target: 0.72, expense: 0.25, growth: 0.03, hard: 2.0, float_: 1.0, yield_: 0.04, lev: 3.0, cap0: 100, exp0: 250 };
    function run(d, v) {
      var N = B.exp0, K = B.cap0, out = { prem: [], cap: [], cr: [], profit: [], con: [] };
      for (var t = 0; t < MKT.length; t++) {
        var L = B.loss0 * Math.pow(1 + v.infl, t), A = L / B.target, M = A * MKT[t];
        var P = M + d * Math.max(0, A - M), gap = P / M - 1;
        if (t > 0) N = N * (1 + B.growth + B.hard * Math.max(0, MKT[t] - 1) - v.elast * gap);
        var prem = N * P, con = prem > B.lev * K;
        if (con) { N = B.lev * K / P; prem = N * P; }
        var claims = N * L * (1 + v.sel * Math.max(gap, 0)) + (t === CAT_YEAR ? v.cat * prem : 0);
        var inv = B.yield_ * B.float_ * prem, profit = prem * (1 - B.expense) - claims + inv;
        K += profit;
        out.prem.push(prem); out.cap.push(K); out.cr.push((claims + B.expense * prem) / prem); out.profit.push(profit); out.con.push(con);
      }
      out.cum = out.profit.reduce(function (a, b) { return a + b; }, 0);
      return out;
    }
    QB.widget(el, {
      title: "Hold your price",
      sub: "You run a motor insurer with 250 of premiums on 100 of capital. For three years rivals cut prices below what claims will cost; then a catastrophe hits everyone; then capital is scarce and prices overshoot. Choose how much of the gap to a fair price you keep while rivals cut. Keep too little and you lose money and capital; keep it all and you lose customers.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "disc", label: "Share of the gap to a fair price you keep", min: 0, max: 1, step: 0.05, value: 0.7, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "elast", label: "Customers lost per 1% you are dearer", min: 0.5, max: 3, step: 0.1, value: 1.5, fmt: function (x) { return x.toFixed(1) + "%"; } },
        { k: "sel", label: "Claims rise per 1% dearer (the good risks leave)", min: 0, max: 0.8, step: 0.05, value: 0.3, fmt: function (x) { return x.toFixed(2) + "%"; } },
        { k: "cat", label: "The catastrophe, in points of premium", min: 0, max: 0.4, step: 0.02, value: 0.2, fmt: function (x) { return (100 * x).toFixed(0) + " pts"; } },
        { k: "infl", label: "Claims inflation a year", min: 0.02, max: 0.1, step: 0.005, value: 0.05, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v.disc, v), f = run(0, v), ys = [];
        for (var k = 1; k <= MKT.length; k++) ys.push(k);
        var hi = Math.max.apply(null, r.prem.concat(f.prem)) * 1.1;
        var a = g[0].axes({ x: [1, MKT.length], y: [0, hi], title: "Premiums written each year (yours green, following the market red)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        a.line(ys, f.prem, { color: C.loss, width: 2.0 });
        a.line(ys, r.prem, { color: C.gain, width: 2.6 });
        var hc = Math.max.apply(null, r.cap.concat(f.cap)) * 1.1;
        var b = g[1].axes({ x: [1, MKT.length], y: [0, hc], title: "Capital at each year-end (yours green, following the market red)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.line(ys, f.cap, { color: C.loss, width: 2.0 });
        b.line(ys, r.cap, { color: C.gain, width: 2.6 });
        var best = null;
        for (var d = 0; d <= 1.0001; d += 0.05) { var q = run(d, v); if (best === null || q.cum > best[1]) best = [d, q.cum]; }
        s.r = r; s.f = f; s.best = best;
      },
      readout: function (v, s) {
        var r = s.r, worst = Math.max.apply(null, r.cr);
        var yrs = r.con.reduce(function (a, b) { return a + (b ? 1 : 0); }, 0);
        return [["ten years' profit (following the market)", r.cum.toFixed(0) + " (" + s.f.cum.toFixed(0) + ")"],
                ["capital at the end (following the market)", r.cap[r.cap.length - 1].toFixed(0) + " (" + s.f.cap[s.f.cap.length - 1].toFixed(0) + ")"],
                ["worst combined ratio", (100 * worst).toFixed(0)],
                ["years held back by capital", yrs + " of 10"],
                ["the best share to keep, on a 5% grid", (100 * s.best[0]).toFixed(0) + "% (" + s.best[1].toFixed(0) + ")"]];
      },
      note: "As in the film: following the market makes about 94 over ten years and leaves 194 of capital, after falling to 33 in the catastrophe year and being held back by capital for three years; keeping the whole gap makes about 349; keeping about 70% of it makes the most, about 436. Every input is an assumption of the Works.",
    });
  };

  W.feewar = function (el) {
    var B = { aum0: 100, rival: 0.0005 };
    function run(fee, v, years, crash) {
      var a = B.aum0, out = { aum: [], profit: [] };
      for (var t = 0; t < years; t++) {
        var rev = fee * a, cost = v.fixed + v.variable * a, flow = a * (v.pull - v.sens * Math.max(0, fee - B.rival));
        var ret = (crash && t === 2) ? -0.30 : v.market;
        out.aum.push(a); out.profit.push(rev - cost);
        a = a + a * (ret - fee) + flow;
      }
      out.end = a;
      out.cum = out.profit.reduce(function (x, y) { return x + y; }, 0);
      return out;
    }
    QB.widget(el, {
      title: "Keep your fee",
      sub: "You run an active fund manager with $100bn at a fee of 0.60% a year. An index rival has just halved its fee to 0.05%. Your funds earn the market's return before your fee; new money arrives steadily, and customers leave faster the more you charge above the index fund. Choose your fee and see your assets and profits over twenty years against a manager that keeps 0.60%.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "fee", label: "Your fee", min: 0.002, max: 0.008, step: 0.0005, value: 0.0045, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
        { k: "sens", label: "Assets lost a year per point of fee above the index's", min: 2, max: 40, step: 1, value: 12, fmt: function (x) { return x.toFixed(0) + "%"; } },
        { k: "market", label: "The market's return a year", min: 0, max: 0.1, step: 0.005, value: 0.06, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "pull", label: "New money a year if fees were equal", min: 0, max: 0.08, step: 0.005, value: 0.03, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "fixed", label: "Fixed costs a year ($bn)", min: 0.05, max: 0.5, step: 0.01, value: 0.2, fmt: function (x) { return "$" + x.toFixed(2) + "bn"; } },
        { k: "variable", label: "Costs per dollar of assets", min: 0.0005, max: 0.003, step: 0.0001, value: 0.0015, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
        { k: "crash", label: "A 30% market fall in year 3 (0 = no, 1 = yes)", min: 0, max: 1, step: 1, value: 0, fmt: function (x) { return x > 0.5 ? "yes" : "no"; } },
      ],
      draw: function (g, v, s) {
        var crash = v.crash > 0.5, r = run(v.fee, v, 20, crash), k = run(0.006, v, 20, crash), ys = [];
        for (var t = 1; t <= 20; t++) ys.push(t);
        var hi = Math.max.apply(null, r.aum.concat(k.aum)) * 1.1;
        var a = g[0].axes({ x: [1, 20], y: [0, hi], title: "Assets under management, $bn (yours green, keeping 0.60% red)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        a.line(ys, k.aum, { color: C.loss, width: 2.0 });
        a.line(ys, r.aum, { color: C.gain, width: 2.6 });
        var pr = r.profit.concat(k.profit).map(function (x) { return 1000 * x; });
        var lo = Math.min(0, Math.min.apply(null, pr)) * 1.1, hp = Math.max.apply(null, pr) * 1.1;
        var b = g[1].axes({ x: [1, 20], y: [lo, hp], title: "Profit each year, $m (yours green, keeping 0.60% red)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.line(ys, k.profit.map(function (x) { return 1000 * x; }), { color: C.loss, width: 2.0 });
        b.line(ys, r.profit.map(function (x) { return 1000 * x; }), { color: C.gain, width: 2.6 });
        var r10 = run(v.fee, v, 10, crash), k10 = run(0.006, v, 10, crash);
        s.r = r; s.k = k; s.r10 = r10; s.k10 = k10;
        s.flow = v.pull - v.sens * Math.max(0, v.fee - B.rival);
        s.low = v.variable + v.fixed / B.aum0;
      },
      readout: function (v, s) {
        return [["your net new money a year", (100 * s.flow).toFixed(1) + "% of assets"],
                ["profit over 10 years (keeping 0.60%)", "$" + s.r10.cum.toFixed(2) + "bn ($" + s.k10.cum.toFixed(2) + "bn)"],
                ["profit over 20 years (keeping 0.60%)", "$" + s.r.cum.toFixed(2) + "bn ($" + s.k.cum.toFixed(2) + "bn)"],
                ["assets after 20 years (keeping 0.60%)", "$" + s.r.end.toFixed(0) + "bn ($" + s.k.end.toFixed(0) + "bn)"],
                ["the fee that just covers your costs today", (100 * s.low).toFixed(2) + "%"]];
      },
      note: "As in the film: keeping 0.60% makes about $2.9bn over ten years and $6.7bn over twenty, ending with $143bn of assets; trimming to 0.45% makes $1.6bn and $4.7bn and ends with $209bn; cutting to 0.30% loses money at first and ends with $303bn. The fee is charged on the whole stock of savings, while customers move a few per cent a year. Every input is an assumption of the Works.",
    });
  };

  W.debtcliff = function (el) {
    var B = { e0: 100, fees: 0.02, conv: 0.60, tax: 0.25, spread: 0.01, years: 5 };
    function run(lev, v, storm) {
      var g = storm ? [v.growth, v.growth, v.depth, 0.20, 0.10] : [v.growth, v.growth, v.growth, v.growth, v.growth];
      var price = B.e0 * v.entry, debt0 = lev * B.e0, eq = price * (1 + B.fees) - debt0;
      var r = v.rate + B.spread * Math.max(0, lev - 3), e = B.e0, d = debt0, cov = [];
      for (var t = 0; t < B.years; t++) {
        e = e * (1 + g[t]);
        var i = r * Math.max(d, 0), c = i > 0 ? e / i : 99;
        cov.push(Math.min(c, 9));
        if (c < v.covenant) return { eq: eq, def: true, year: t + 1, moic: 0, cov: cov, rate: r };
        d = d - (B.conv * e - (1 - B.tax) * i);
      }
      var m = storm ? v.entry - 1 : v.entry, val = e * m - d;
      return { eq: eq, def: false, year: null, moic: val / eq, cov: cov, rate: r };
    }
    QB.widget(el, {
      title: "How much debt?",
      sub: "You buy a company with EBITDA of $100m at a multiple of its EBITDA, plus 2% in fees. Choose how many turns of EBITDA to borrow. 60% of EBITDA becomes cash for interest and repayment; lenders charge more as the debt grows and take the company if EBITDA falls below the covenant times the interest. You sell after five years: at the same multiple in calm years, one turn lower after a recession in year three.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "lev", label: "Turns of debt (debt over EBITDA)", min: 0, max: 8, step: 0.5, value: 6, fmt: function (x) { return x.toFixed(1) + "x"; } },
        { k: "depth", label: "The recession's fall in EBITDA in year 3", min: -0.5, max: -0.05, step: 0.05, value: -0.25, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "covenant", label: "The covenant: EBITDA over interest at least", min: 1.0, max: 3.0, step: 0.1, value: 1.5, fmt: function (x) { return x.toFixed(1) + "x"; } },
        { k: "growth", label: "EBITDA growth in calm years", min: 0, max: 0.15, step: 0.01, value: 0.07, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "entry", label: "Price, in multiples of EBITDA", min: 6, max: 16, step: 0.5, value: 10, fmt: function (x) { return x.toFixed(1) + "x"; } },
        { k: "rate", label: "Interest on the first three turns", min: 0.03, max: 0.12, step: 0.005, value: 0.06, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
      ],
      draw: function (g, v, s) {
        var calm = run(v.lev, v, false), storm = run(v.lev, v, true), ys = [1, 2, 3, 4, 5];
        var a = g[0].axes({ x: [1, 5], y: [0, 9], title: "EBITDA over interest through the recession (the covenant dashed)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(1) + "x"; } });
        a.hline(v.covenant, { color: C.loss, dash: [4, 4] });
        a.line(ys.slice(0, storm.cov.length), storm.cov, { color: C.gain, width: 2.6 });
        var levs = [], cm = [], sm = [], ex = [];
        for (var l = 0; l <= 8.0001; l += 0.5) { levs.push(l); var c1 = run(l, v, false).moic, s1 = run(l, v, true).moic; cm.push(c1); sm.push(s1); ex.push(0.7 * c1 + 0.3 * s1); }
        var hi = Math.max.apply(null, cm) * 1.1;
        var b = g[1].axes({ x: [0, 8], y: [0, hi], title: "Multiple of your money by turns of debt: calm (green), recession (red), expected at 30% (gold)",
                            xfmt: function (x) { return x.toFixed(0) + "x"; }, yfmt: function (y) { return y.toFixed(1) + "x"; } });
        b.line(levs, cm, { color: C.gain, width: 2.2 });
        b.line(levs, sm, { color: C.loss, width: 2.2 });
        b.line(levs, ex, { color: "#F6C453", width: 2.6 });
        var bi = 0; for (var k = 0; k < ex.length; k++) if (ex[k] > ex[bi]) bi = k;
        var cliff = null; for (var k2 = 0; k2 < sm.length; k2++) if (sm[k2] === 0) { cliff = levs[k2]; break; }
        s.calm = calm; s.storm = storm; s.best = levs[bi]; s.cliff = cliff;
      },
      readout: function (v, s) {
        return [["your money in; the interest rate", "$" + s.calm.eq.toFixed(0) + "m; " + (100 * s.calm.rate).toFixed(1) + "%"],
                ["five calm years: multiple of your money", s.calm.moic.toFixed(2) + "x"],
                ["with a recession", s.storm.def ? "covenant broken in year " + s.storm.year + ": lost to the lenders" : s.storm.moic.toFixed(2) + "x"],
                ["the best debt at a 30% chance of recession", s.best.toFixed(1) + "x"],
                ["the cliff: debt at which a recession breaks the covenant", s.cliff === null ? "none up to 8x" : s.cliff.toFixed(1) + "x"]];
      },
      note: "As in the film: in calm years two turns of debt make 1.89x and seven make 2.57x; with a recession two make 1.36x, six 1.30x, and seven break the covenant in year three. At a 30% chance of recession the best bet is six turns, just short of the cliff at 6.5. Every input is an assumption of the Works.",
    });
  };

  W.interchange = function (el) {
    function net(v) {
      function fee(i) { return i + v.acq + v.net; }
      function acc(i) { return 1 / (1 + Math.exp(v.k * (fee(i) - v.m0))); }
      function rew(i) { return Math.max(0, i - v.cost); }
      function use(i) { return Math.min(0.95, v.u0 + 40 * rew(i)); }
      function vol(i) { return acc(i) * use(i); }
      return { fee: fee, acc: acc, rew: rew, use: use, vol: vol };
    }
    QB.widget(el, {
      title: "Set the interchange",
      sub: "You run a card network. Interchange is what the merchant's bank pays the cardholder's bank on every purchase. The issuer keeps its costs and pays the rest out as rewards, which make people pay by card; merchants pay interchange plus their bank's margin and your fee, and refuse cards when the total is too high. You earn your fee on every card purchase.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "i", label: "Interchange, share of each purchase", min: 0, max: 0.035, step: 0.0005, value: 0.0157, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
        { k: "m0", label: "Merchant fee at which half of shops refuse cards", min: 0.01, max: 0.04, step: 0.001, value: 0.025, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "cost", label: "The issuer's costs (fraud, funding, service)", min: 0.002, max: 0.012, step: 0.0005, value: 0.006, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
        { k: "u0", label: "Spending on cards with no rewards", min: 0.1, max: 0.6, step: 0.05, value: 0.30, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "acq", label: "The merchant's bank's margin", min: 0.001, max: 0.008, step: 0.0005, value: 0.003, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
        { k: "net", label: "Your network fee", min: 0.0005, max: 0.003, step: 0.0005, value: 0.0015, fmt: function (x) { return (100 * x).toFixed(2) + "%"; } },
      ],
      draw: function (g, v, s) {
        v.k = 250;
        var N = net(v), xs = [], A = [], U = [], V = [];
        for (var x = 0; x <= 0.03501; x += 0.0005) { xs.push(100 * x); A.push(100 * N.acc(x)); U.push(100 * N.use(x)); V.push(100 * N.vol(x)); }
        var a = g[0].axes({ x: [0, 3.5], y: [0, 100], title: "Shops accepting (orange), card use where accepted (blue), card share of all spending (gold)",
                            xfmt: function (x) { return x.toFixed(1) + "%"; }, yfmt: function (y) { return y.toFixed(0) + "%"; } });
        a.line(xs, A, { color: "#F2A65A", width: 2.2 });
        a.line(xs, U, { color: "#7EC8F5", width: 2.2 });
        a.line(xs, V, { color: "#F6C453", width: 2.8 });
        a.vline(100 * v.i, { color: "#9AA3B2", dash: [4, 4] });
        var bi = 0; for (var k = 0; k < V.length; k++) if (V[k] > V[bi]) bi = k;
        var cards = [], cash = [];
        for (var j = 0; j < xs.length; j++) {
          var ii = xs[j] / 100, rise = N.fee(ii) * N.use(ii);
          cards.push(10000 * (N.rew(ii) - rise)); cash.push(-10000 * rise);
        }
        var lo = Math.min.apply(null, cash) * 1.1;
        var b = g[1].axes({ x: [0, 3.5], y: [lo, 0], title: "A year's cost of card fees in prices, on $10,000 of spending: card user (blue), cash payer (grey)",
                            xfmt: function (x) { return x.toFixed(1) + "%"; }, yfmt: function (y) { return "$" + y.toFixed(0); } });
        b.line(xs, cards, { color: "#7EC8F5", width: 2.4 });
        b.line(xs, cash, { color: "#C9D3E0", width: 2.4 });
        var f = N.fee(v.i), r = N.rew(v.i);
        s.best = xs[bi]; s.vol = N.vol(v.i); s.acc = N.acc(v.i); s.use = N.use(v.i);
        s.split = [100 * (1 - f), 100 * r, 100 * (v.i - r), 100 * v.acq, 100 * v.net];
        s.card = 10000 * (r - f * N.use(v.i)); s.cash = -10000 * f * N.use(v.i); s.earn = v.net * N.vol(v.i);
      },
      readout: function (v, s) {
        var p = s.split;
        return [["shops accepting; card use where accepted", (100 * s.acc).toFixed(0) + "%; " + (100 * s.use).toFixed(0) + "%"],
                ["card share of all spending", (100 * s.vol).toFixed(0) + "%"],
                ["the best interchange for card spending", s.best.toFixed(2) + "%"],
                ["a $100 purchase: merchant / rewards / issuer / acquirer / you", "$" + p[0].toFixed(2) + " / $" + p[1].toFixed(2) + " / $" + p[2].toFixed(2) + " / $" + p[3].toFixed(2) + " / $" + p[4].toFixed(2)],
                ["a year on $10,000: card user / cash payer", "-$" + Math.abs(s.card).toFixed(0) + " / -$" + Math.abs(s.cash).toFixed(0)],
                ["your fees, per $100 of all spending", "$" + (100 * s.earn).toFixed(3)]];
      },
      note: "As in the film: at 0.5% interchange issuers have nothing to give back and 29% of spending goes on cards; at 3% most shops refuse and 8% does; the best fee, about 1.57%, puts 53% on cards. A $100 purchase then leaves the shop $97.98. Cash payers pay the higher prices without the rewards. Every input is an assumption of the Works.",
    });
  };

  W.datafeed = function (el) {
    function ninv(p) {
      var a = [-39.6968302866538, 220.946098424521, -275.928510446969, 138.357751867269, -30.6647980661472, 2.50662827745924];
      var b = [-54.4760987982241, 161.585836858041, -155.698979859887, 66.8013118877197, -13.2806815528857];
      var c = [-0.00778489400243029, -0.322396458041136, -2.40075827716184, -2.54973253934373, 4.37466414146497, 2.93816398269878];
      var d = [0.00778469570904146, 0.32246712907004, 2.445134137143, 3.75440866190742];
      var q, r;
      if (p < 0.02425) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
      if (p > 1 - 0.02425) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
      q = p - 0.5; r = q * q;
      return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
    }
    var N = 500, YEARS = 15, RATE = 0.08;
    function run(g, v) {
      var m = [], stay = [], i, t, k, p = v.price0, cust = [], rev = [], pv = 0;
      for (i = 0; i < N; i++) { m.push(v.switch * Math.exp(v.sigma * ninv((i + 0.5) / N))); stay.push(true); }
      for (t = 0; t < YEARS; t++) {
        if (t) p *= 1 + g;
        var prem = Math.max(0, p - v.alt) * v.horizon;
        for (var it = 0; it < 50; it++) {
          var left = 0; for (i = 0; i < N; i++) if (!stay[i]) left++;
          var gone = left / N, moved = false;
          for (i = 0; i < N; i++) if (stay[i] && m[i] * (1 - v.spill * gone) < prem) { stay[i] = false; moved = true; }
          if (!moved) break;
        }
        k = 0; for (i = 0; i < N; i++) if (stay[i]) k++;
        cust.push(k * 1000 / N); rev.push(p * k * 1000 / N / 1000); pv += rev[t] / Math.pow(1 + RATE, t);
      }
      return { cust: cust, rev: rev, pv: pv, price: p };
    }
    QB.widget(el, {
      title: "Raise the price of a data feed",
      sub: "A thousand firms pay for your feed. A rival sells something close for less; leaving you costs each customer a one-off sum, different for each. A customer leaves when a few years of the price gap exceed its cost of leaving, and every departure makes leaving easier for the rest. You raise the price every year.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "g", label: "Your yearly price rise", min: 0, max: 0.30, step: 0.01, value: 0.07, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "switch", label: "Typical one-off cost of leaving ($ thousand)", min: 200, max: 1600, step: 50, value: 800, fmt: function (x) { return "$" + x.toFixed(0) + "k"; } },
        { k: "spill", label: "How much each departure eases the rest", min: 0, max: 0.9, step: 0.05, value: 0.5, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "alt", label: "The rival's price ($ thousand a year)", min: 20, max: 95, step: 5, value: 60, fmt: function (x) { return "$" + x.toFixed(0) + "k"; } },
        { k: "horizon", label: "Years of savings a customer weighs", min: 1, max: 6, step: 0.5, value: 3, fmt: function (x) { return x.toFixed(1); } },
        { k: "sigma", label: "Spread of customers' costs of leaving", min: 0.2, max: 1.4, step: 0.1, value: 0.8, fmt: function (x) { return x.toFixed(1); } },
      ],
      draw: function (g, v, s) {
        v.price0 = 100;
        var mine = run(v.g, v), fast = run(0.25, v), flat = run(0, v), ys = [];
        for (var t = 0; t < YEARS; t++) ys.push(t);
        var a = g[0].axes({ x: [0, YEARS - 1], y: [0, 1000], title: "Customers who stay: your rise (green), 25% a year (red), no rise (grey)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        a.line(ys, flat.cust, { color: "#9AA3B2", width: 1.8 });
        a.line(ys, fast.cust, { color: C.loss, width: 2.0 });
        a.line(ys, mine.cust, { color: C.gain, width: 2.6 });
        var gs = [], pvs = [], bi = 0;
        for (var r = 0; r <= 0.3001; r += 0.01) { gs.push(100 * r); pvs.push(run(r, v).pv); }
        for (var k = 0; k < pvs.length; k++) if (pvs[k] > pvs[bi]) bi = k;
        var b = g[1].axes({ x: [0, 30], y: [0, Math.max.apply(null, pvs) * 1.1], title: "Value of 15 years of revenue at 8%, by yearly rise ($m)",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return "$" + y.toFixed(0) + "m"; } });
        b.line(gs, pvs, { color: "#F6C453", width: 2.6 });
        b.vline(100 * v.g, { color: "#9AA3B2", dash: [4, 4] });
        var cliff = null; for (var t2 = 0; t2 < YEARS; t2++) if (mine.cust[t2] < 500) { cliff = t2; break; }
        s.mine = mine; s.best = gs[bi]; s.bestpv = pvs[bi]; s.flat = flat.pv; s.cliff = cliff;
      },
      readout: function (v, s) {
        return [["customers left after 15 years", s.mine.cust[YEARS - 1].toFixed(0) + " of 1,000"],
                ["the year half have gone", s.cliff === null ? "not within 15 years" : "year " + s.cliff],
                ["value of 15 years at your rise", "$" + s.mine.pv.toFixed(0) + "m (no rise: $" + s.flat.toFixed(0) + "m)"],
                ["the best yearly rise", s.best.toFixed(0) + "%: $" + s.bestpv.toFixed(0) + "m"]];
      },
      note: "As in the film: with these defaults the best rise is about 7% a year, worth $1,156m over fifteen years against $919m for holding the price; at 15% half the customers are gone by year 7 and at 25% by year 5. The widget uses 500 evenly spaced customers rather than the film's random thousand, so its numbers differ slightly. Every input is an assumption of the Works.",
    });
  };
})();
