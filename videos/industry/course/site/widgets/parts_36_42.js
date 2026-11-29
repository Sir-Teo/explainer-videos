// Interactives for Parts 36-42.
(function () {
  "use strict";
  var C = QB.C, W = QB.W;

  // ---- Part 36: run a software company (the Works' Saas in explainer/industry/works/saas.py) ---------------------------
  // ARR moves each quarter by new business from ramped salespeople (crowded as the team grows), expansion and churn;
  // extra budget buys salespeople (hired at the start of each year) or engineering, which builds a decaying product stock
  // that lowers churn and lifts expansion and sales; an optional price rise in the third quarter.
  W.saasrun = function (el) {
    var ARR0 = 200e6, REPS0 = 100, PROD = 0.45e6, RAMP = 2, REPCOST = 0.7e6, MARKET = 300, RND0 = 40e6, GA = 0.10;
    var SCALE = 150e6, DECAY = 0.20, CUT = 0.5, LIFT = 0.6, SLIFT = 0.3, BILL = 0.5, BUMP = 0.03, ELAST = 1.5, Q = 20;
    function run(v, extra, share) {
      var gm = v.gm / 100, churn0 = v.churn / 100, exp0 = v.exp / 100, rise = v.rise / 100, raiseAt = rise > 0 ? 2 : -99;
      var arr = ARR0, hires = [], stock = 0, out = { arr: [], margin: [], cash: 0 };
      for (var t = 0; t < Q; t++) {
        if (t % 4 === 0 && extra > 0) hires.push([t, extra * share / REPCOST]);
        var rndx = extra * (1 - share);
        stock = stock * Math.pow(1 - DECAY, 0.25) + rndx / 4;
        var q = stock / SCALE, ramped = REPS0, hired = 0;
        for (var i = 0; i < hires.length; i++) { hired += hires[i][1]; if (t - hires[i][0] >= RAMP) ramped += hires[i][1]; }
        var reps = REPS0 + hired, churn = churn0 * (1 - CUT * q), pq = 0;
        if (t >= raiseAt && t < raiseAt + 4) { pq = rise / 4; churn += BUMP; }
        var unit = t >= raiseAt ? Math.pow(1 + rise, 1 - ELAST) : 1;
        var crowd = (1 + REPS0 / MARKET) / (1 + reps / MARKET);
        var nw = ramped * PROD * (1 + SLIFT * q) * crowd * unit / 4;
        var start = arr;
        arr = arr + nw + arr * exp0 * (1 + LIFT * q) / 4 + arr * pq - arr * churn / 4;
        var rev = (start + arr) / 8, op = gm * rev - reps * REPCOST / 4 - (RND0 + rndx) / 4 - GA * rev;
        out.arr.push(arr); out.margin.push(op / rev); out.cash += op + BILL * (arr - start);
      }
      return out;
    }
    QB.widget(el, {
      title: "Run a software company",
      sub: "Your company rents its software by the year: $200m of annual recurring revenue (ARR), 100 salespeople and $40m of engineering. Set how many customers leave and how much the rest add, the gross margin, an extra budget and how it is split between salespeople and engineers, and a price rise in the third quarter. Five years, quarter by quarter.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "churn", label: "ARR lost each year to customers leaving or cutting back, %", min: 2, max: 20, step: 0.5, value: 8, fmt: function (x) { return x.toFixed(1) + "%"; } },
        { k: "exp", label: "ARR added each year by customers who stay, %", min: 0, max: 30, step: 0.5, value: 10, fmt: function (x) { return x.toFixed(1) + "%"; } },
        { k: "gm", label: "Gross margin, %", min: 50, max: 90, step: 1, value: 78, fmt: function (x) { return x + "%"; } },
        { k: "extra", label: "Extra budget a year, $m", min: 0, max: 80, step: 5, value: 30, fmt: function (x) { return "$" + x + "m"; } },
        { k: "share", label: "Share of it spent on salespeople (the rest on engineers), %", min: 0, max: 100, step: 5, value: 50, fmt: function (x) { return x + "%"; } },
        { k: "rise", label: "Price rise in the third quarter, %", min: 0, max: 25, step: 1, value: 0, fmt: function (x) { return x + "%"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v, v.extra * 1e6, v.share / 100), base = run({ churn: v.churn, exp: v.exp, gm: v.gm, rise: 0 }, 0, 0.5);
        var xs = []; for (var t = 1; t <= Q; t++) xs.push(t / 4);
        var top = Math.max(Math.max.apply(null, r.arr), Math.max.apply(null, base.arr)) / 1e6;
        var a = g[0].axes({ x: [0, 5], y: [0, top * 1.1], title: "ARR, $m", xfmt: function (x) { return "yr " + x.toFixed(0); },
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(xs, base.arr.map(function (x) { return x / 1e6; }), { color: C.muted, width: 1.6, dash: [5, 4] });
        a.line(xs, r.arr.map(function (x) { return x / 1e6; }), { color: C.spot, width: 2.6 });
        var shares = [], arr5 = [], cash5 = [];
        for (var sh = 0; sh <= 100; sh += 10) { var rr = run(v, v.extra * 1e6, sh / 100); shares.push(sh); arr5.push(rr.arr[Q - 1] / 1e6); cash5.push(rr.cash / 1e6); }
        var lo = Math.min(Math.min.apply(null, arr5), Math.min.apply(null, cash5)), hi = Math.max(Math.max.apply(null, arr5), Math.max.apply(null, cash5));
        var b = g[1].axes({ x: [0, 100], y: [Math.min(0, lo), hi * 1.1], title: "After five years by share to salespeople: ARR (gold), cash (green), $m",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return y.toFixed(0); } });
        b.line(shares, arr5, { color: C.spot, width: 2.2 });
        b.line(shares, cash5, { color: C.gain, width: 2.2 });
        b.vline(v.share, { color: C.p, dash: [5, 4], width: 1.4 });
        s.r = r; s.base = base;
      },
      readout: function (v, s) {
        var r = s.r, g5 = r.arr[Q - 1] / r.arr[Q - 5] - 1;
        return [["ARR after five years; without the extra budget", "$" + (r.arr[Q - 1] / 1e6).toFixed(0) + "m; $" + (s.base.arr[Q - 1] / 1e6).toFixed(0) + "m"],
                ["growth in year five; operating margin in year five", (100 * g5).toFixed(1) + "%; " + (100 * r.margin[Q - 1]).toFixed(1) + "%"],
                ["cash generated over five years", (r.cash < 0 ? "-" : "") + "$" + Math.abs(r.cash / 1e6).toFixed(0) + "m"],
                ["net revenue retention at the start", (100 * (1 - v.churn / 100 + v.exp / 100)).toFixed(0) + "%"]];
      },
      note: "As in the film: with churn of 8% and expansion of 10%, an extra $30m a year split half and half ends five years with about $588m of ARR; all on engineers, about $561m but the most cash ($706m) and the highest margin; all on salespeople, about $581m and the least cash ($440m). A 10% price rise in the third quarter, with no extra budget, adds about $9m of ARR. Every input is an assumption, not any company's figures.",
    });
  };
  // ---- Part 37: run a cloud region (the Works' Region in explainer/industry/works/cloud.py) -----------------------------
  // Capacity for next year is ordered this year: expected demand / max utilization x (1 + buffer). Demand above what can
  // be sold is turned away and a share of it never returns. Profit is revenue less depreciation of halls and servers,
  // electricity (busy and idle draw, grossed up by PUE) and staff. Averaged over 300 seeded runs of eight years.
  W.cloudbuild = function (el) {
    var D0 = 80, CAP0 = 100, MAXU = 0.85, REV = 18e6, HALL = 11e6, HLIFE = 25, SERV = 30e6, OPEX = 3e6, PUE = 1.25, IDLE = 0.35;
    var YEARS = 8, PATHS = 300;
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    var Z = [], r = rng(7);
    for (var i = 0; i < PATHS * YEARS; i++) { var u1 = Math.max(r(), 1e-12), u2 = r(); Z.push(Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2)); }
    function year(v, cap, demand) {
      var used = Math.min(demand, MAXU * cap), turned = demand - used, rev = used * REV;
      var dep = cap * (HALL / HLIFE + SERV / v.life), energy = (used + IDLE * (cap - used)) * 8760 * PUE * v.power;
      var opex = cap * OPEX;
      return { cap: cap, demand: demand, used: used, turned: turned, rev: rev, profit: rev - dep - energy - opex };
    }
    function path(v, buffer, k) {
      var g = v.growth / 100, sg = v.sigma / 100, lv = v.leave / 100, d = D0, cap = CAP0, out = [];
      for (var t = 0; t < YEARS; t++) {
        var y = year(v, cap, d); out.push(y);
        d = (d - lv * y.turned) * (1 + g + sg * Z[k * YEARS + t]);
        var want = (y.demand - lv * y.turned) * (1 + g) / MAXU * (1 + buffer);
        cap = Math.max(cap, want);
      }
      return out;
    }
    function sim(v, buffer) {
      var tot = { rev: 0, profit: 0, used: 0, cap: 0, turned: 0, demand: 0 };
      for (var k = 0; k < PATHS; k++) { var p = path(v, buffer, k);
        for (var t = 0; t < YEARS; t++) for (var key in tot) tot[key] += p[t][key]; }
      return { profit: tot.profit / PATHS, util: tot.used / tot.cap, lost: tot.turned / tot.demand, margin: tot.profit / tot.rev };
    }
    QB.widget(el, {
      title: "Run a cloud region",
      sub: "You run a cloud region of 100 MW with 80 MW rented out. Each year you order next year's capacity: the demand you expect, divided by the 85% you can sell, plus a buffer. Too little and customers are turned away, and some never come back; too much and servers depreciate in empty halls. Eight years, 300 runs of luck.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "buffer", label: "Buffer over the rule, %", min: -20, max: 60, step: 5, value: 5, fmt: function (x) { return (x > 0 ? "+" : "") + x + "%"; } },
        { k: "growth", label: "Expected growth of demand a year, %", min: 5, max: 45, step: 1, value: 25, fmt: function (x) { return x + "%"; } },
        { k: "sigma", label: "Spread of each year's growth, points", min: 2, max: 30, step: 1, value: 12, fmt: function (x) { return x + " pts"; } },
        { k: "leave", label: "Share of turned-away demand that never returns, %", min: 0, max: 90, step: 5, value: 50, fmt: function (x) { return x + "%"; } },
        { k: "life", label: "Servers' assumed life, years", min: 3, max: 7, step: 1, value: 6, fmt: function (x) { return x + " yrs"; } },
        { k: "power", label: "Electricity, $ a MWh", min: 30, max: 200, step: 10, value: 80, fmt: function (x) { return "$" + x; } },
      ],
      draw: function (g, v, s) {
        var b = v.buffer / 100, one = path(v, b, 0), xs = [];
        for (var t = 0; t < YEARS; t++) xs.push(t);
        var top = Math.max.apply(null, one.map(function (y) { return Math.max(y.cap, y.demand); }));
        var a = g[0].axes({ x: [0, YEARS - 1], y: [0, top * 1.1], title: "One run: capacity (gold), demand (blue), MW", xfmt: function (x) { return "yr " + x.toFixed(0); },
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(xs, one.map(function (y) { return y.cap; }), { color: C.spot, width: 2.6 });
        a.line(xs, one.map(function (y) { return y.demand; }), { color: C.p, width: 2.2 });
        var bs = [], pr = [];
        for (var x = -20; x <= 60; x += 5) { bs.push(x); pr.push(sim(v, x / 100).profit / 1e9); }
        var lo = Math.min(0, Math.min.apply(null, pr)), hi = Math.max.apply(null, pr);
        var c = g[1].axes({ x: [-20, 60], y: [lo, hi * 1.15], title: "Profit over eight years by buffer, $bn", xfmt: function (x) { return x.toFixed(0) + "%"; },
                            yfmt: function (y) { return y.toFixed(0); } });
        c.line(bs, pr, { color: C.gain, width: 2.4 });
        c.vline(v.buffer, { color: C.p, dash: [5, 4], width: 1.4 });
        var best = bs[pr.indexOf(hi)];
        s.r = sim(v, b); s.best = best; s.bestp = hi;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["profit over eight years; the best buffer and its profit", "$" + (r.profit / 1e9).toFixed(2) + "bn; " + (s.best > 0 ? "+" : "") + s.best + "%, $" + s.bestp.toFixed(2) + "bn"],
                ["capacity in use", (100 * r.util).toFixed(1) + "%"],
                ["demand turned away", (100 * r.lost).toFixed(1) + "%"],
                ["operating margin", (100 * r.margin).toFixed(1) + "%"]];
      },
      note: "As in the film: with these settings the best buffer is about +5%, earning about $9.5bn over eight years (the film's own runs give $9.7bn) with about 80% of capacity in use and under 2% of demand turned away; at -20% the region turns away 18% of demand and earns about $6.6bn; servers written off over four years instead of six cut the margin from about 36% to 18%. The runs of luck differ from the film's, so the numbers differ slightly. Every input is an assumption, not any company's figures.",
    });
  };
})();
