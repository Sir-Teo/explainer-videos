// Interactives for Parts 50-56.
(function () {
  "use strict";
  var C = QB.C, W = QB.W;

  // Part 50: the Works' hospital (explainer/industry/works/hospital.py), five years of wages against public prices.
  W.hospitalboard = function (el) {
    var PAY = ["Medicare", "Medicaid", "commercial", "uninsured"];
    var H = { beds: 300, occ: 0.73, alos: 4.8, staff: 1650, supplies: 3000, fixed: 125e6,
              mix: { Medicare: 0.45, Medicaid: 0.18, commercial: 0.32, uninsured: 0.05 },
              price: { Medicare: 15900, Medicaid: 14300, commercial: 28500, uninsured: 1500 },
              lineCases: 1800, lineMix: { Medicare: 0, Medicaid: 0.62, commercial: 0.33, uninsured: 0.05 }, lineFixed: 25e6 };
    function year(p, sd, sc, fx, mx, close, n) {
      var k, m = {};
      for (k = 0; k < 4; k++) m[PAY[k]] = mx[PAY[k]];
      if (close) {
        var nm = n - H.lineCases;
        for (k = 0; k < 4; k++) m[PAY[k]] = (mx[PAY[k]] * n - H.lineMix[PAY[k]] * H.lineCases) / nm;
        n = nm; fx = fx - H.lineFixed;
      }
      var varCase = sd * H.alos + sc, rev = 0;
      for (k = 0; k < 4; k++) rev += m[PAY[k]] * n * p[PAY[k]];
      var cost = n * varCase + fx;
      return { margin: (rev - cost) / rev, rev: rev, cost: cost, n: n };
    }
    function budget(raise, v) {
      var p = {}, mx = {}, k, t, out = [];
      for (k = 0; k < 4; k++) { p[PAY[k]] = H.price[PAY[k]]; mx[PAY[k]] = H.mix[PAY[k]]; }
      var sd = H.staff * (1 - v.cut), sc = H.supplies, fx = H.fixed, n = H.beds * H.occ * 365 / H.alos;
      for (t = 0; t <= 5; t++) {
        if (t) {
          sd *= 1 + v.wages; sc *= 1.03; fx *= 1.025;
          p.Medicare *= 1 + v.medicare; p.Medicaid *= 1.01; p.commercial *= 1 + raise;
          var lost = Math.max(0, raise - v.tol) * 2.0;
          if (lost) {
            var gone = mx.commercial * lost;
            n = n * (1 - gone);
            for (k = 0; k < 4; k++) mx[PAY[k]] = (mx[PAY[k]] - (PAY[k] === "commercial" ? gone : 0)) / (1 - gone);
          }
        }
        var y = year(p, sd, sc, fx, mx, v.close > 0.5, n);
        out.push({ t: t, margin: 100 * y.margin, share: 100 * mx.commercial, n: y.n });
      }
      return out;
    }
    function pct(x) { return (x < -0.05 ? "-" : "") + Math.abs(x).toFixed(1) + "%"; }
    QB.widget(el, {
      title: "Balance a hospital's budget",
      sub: "You run a 300-bed hospital. Medicare, Medicaid and the uninsured pay less than a case costs; private insurers pay more. Wages rise faster than the public payers' prices. Raise private prices (insurers steer patients elsewhere if you push too hard), close the maternity unit that loses money, or staff more thinly, and watch five years of margin.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "raise", label: "Yearly rise in private insurers' prices", min: 0, max: 0.12, step: 0.005, value: 0.03, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "close", label: "Maternity unit", min: 0, max: 1, step: 1, value: 0, fmt: function (x) { return x > 0.5 ? "closed" : "open"; } },
        { k: "cut", label: "Fewer staff hours per patient-day", min: 0, max: 0.10, step: 0.01, value: 0, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "wages", label: "Wage growth a year", min: 0.02, max: 0.08, step: 0.005, value: 0.05, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "medicare", label: "Medicare's price rise a year", min: 0, max: 0.05, step: 0.002, value: 0.026, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "tol", label: "Rise insurers tolerate before steering patients away", min: 0.02, max: 0.10, step: 0.005, value: 0.06, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
      ],
      draw: function (g, v, s) {
        var mine = budget(v.raise, v), none = budget(0, { wages: v.wages, medicare: v.medicare, tol: v.tol, cut: 0, close: 0 });
        var ts = [0, 1, 2, 3, 4, 5], lo = -14, hi = 12;
        var a = g[0].axes({ x: [0, 5], y: [lo, hi], title: "Operating margin: your plan (green), doing nothing (grey)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0) + "%"; } });
        a.hline(0, { color: "#9AA3B2", dash: [4, 4] });
        a.line(ts, none.map(function (r) { return Math.max(lo, Math.min(hi, r.margin)); }), { color: "#9AA3B2", width: 1.8 });
        a.line(ts, mine.map(function (r) { return Math.max(lo, Math.min(hi, r.margin)); }), { color: C.gain, width: 2.6 });
        var rs = [], fin = [], bi = 0;
        for (var r = 0; r <= 0.12001; r += 0.005) { rs.push(100 * r); fin.push(budget(r, v)[5].margin); }
        for (var k = 0; k < fin.length; k++) if (fin[k] > fin[bi]) bi = k;
        var b = g[1].axes({ x: [0, 12], y: [lo, hi], title: "Margin in year 5, by yearly rise in private prices",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return y.toFixed(0) + "%"; } });
        b.hline(0, { color: "#9AA3B2", dash: [4, 4] });
        b.line(rs, fin.map(function (x) { return Math.max(lo, Math.min(hi, x)); }), { color: "#F6C453", width: 2.6 });
        b.vline(100 * v.raise, { color: "#9AA3B2", dash: [4, 4] });
        s.mine = mine; s.none = none; s.best = rs[bi]; s.bestm = fin[bi];
      },
      readout: function (v, s) {
        var m = s.mine;
        return [["margin now, and in year 5", pct(m[0].margin) + " -> " + pct(m[5].margin)],
                ["doing nothing, year 5", pct(s.none[5].margin)],
                ["privately insured share of patients, year 5", m[5].share.toFixed(1) + "% (now " + m[0].share.toFixed(0) + "%)"],
                ["the best yearly rise in private prices", s.best.toFixed(1) + "%: " + pct(s.bestm) + " in year 5"]];
      },
      note: "As in the film: with these defaults the hospital keeps 2.6% now; doing nothing ends at -10.2% in year 5, raising private prices 3% a year at -2.7%, the best rise (6% a year) at 4.5% and 10% a year at about 0%, because insurers steer patients away; closing maternity with 3% rises ends at 1.0%. Every input is an assumption of the Works.",
    });
  };
  // Part 51: the Works' health plan (explainer/industry/works/healthplan.py): one premium for a town, and who buys.
  W.planpool = function (el) {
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
    var N = 2000, MEAN = 7000, TASTE = 0.5, RV = 0.5, BASE = 2000;
    function people(sigma) {
      var cs = [], ts = [], i;
      for (i = 0; i < N; i++) {
        cs.push(MEAN * Math.exp(sigma * ninv((i + 0.5) / N) - sigma * sigma / 2));
        ts.push(Math.exp(TASTE * ninv((((i * 7919) % N) + 0.5) / N) - TASTE * TASTE / 2));
      }
      return { c: cs, t: ts };
    }
    function result(pop, P, v) {
      var k = 0, claims = 0, net = Math.max(0, P - v.subsidy), i;
      for (i = 0; i < N; i++) {
        var cov = pop.c[i] * Math.exp(-v.deduct / Math.max(pop.c[i], 1));
        var val = (1 + RV) * cov * pop.t[i] * (v.narrow > 0.5 ? 0.75 : 1) + BASE;
        if (val + v.penalty >= net) { k++; claims += cov * (v.narrow > 0.5 ? 0.85 : 1); }
      }
      var avg = k ? claims / k : 0;
      return { share: k / N, avg: avg, cost: avg + v.admin, lr: P ? avg / P : 0 };
    }
    function spiral(pop, v, years) {
      var i, tot = 0;
      for (i = 0; i < N; i++) tot += pop.c[i] * Math.exp(-v.deduct / Math.max(pop.c[i], 1)) * (v.narrow > 0.5 ? 0.85 : 1);
      var P = tot / N + v.admin, out = [];
      for (var y = 0; y < years; y++) {
        var r = result(pop, P, v);
        out.push({ P: P, share: r.share, cost: r.cost, lr: r.lr });
        if (r.share === 0) break;
        P = r.cost;
      }
      return out;
    }
    function usd(x) { return "$" + Math.round(x).toLocaleString("en-US"); }
    QB.widget(el, {
      title: "Price a health plan that everyone pays the same for",
      sub: "A town of people with very different expected medical costs. You must charge them all one premium and take anyone who applies; each year you reprice to what last year's members cost. Who buys, and where does it settle? Try a subsidy, a penalty for going without, a deductible or a narrow network.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "subsidy", label: "Subsidy a member ($ a year)", min: 0, max: 6000, step: 250, value: 0, fmt: function (x) { return usd(x); } },
        { k: "penalty", label: "Penalty for going without ($ a year)", min: 0, max: 3000, step: 250, value: 0, fmt: function (x) { return usd(x); } },
        { k: "deduct", label: "Deductible", min: 0, max: 5000, step: 250, value: 0, fmt: function (x) { return usd(x); } },
        { k: "narrow", label: "Network", min: 0, max: 1, step: 1, value: 0, fmt: function (x) { return x > 0.5 ? "narrow: cheaper, worth less" : "broad"; } },
        { k: "sigma", label: "How much people know of their own costs", min: 0.3, max: 1.1, step: 0.05, value: 0.7, fmt: function (x) { return x.toFixed(2); } },
        { k: "admin", label: "Administration and margin a member", min: 300, max: 1500, step: 50, value: 750, fmt: function (x) { return usd(x); } },
      ],
      draw: function (g, v, s) {
        var pop = people(v.sigma), path = spiral(pop, v, 40), ys = [], P = [], sh = [];
        for (var y = 0; y < Math.min(path.length, 12); y++) { ys.push(y); P.push(path[y].P / 1000); sh.push(100 * path[y].share); }
        var dem = [], ac = [], xs = [];
        for (var p = 3000; p <= 24000; p += 500) {
          var r = result(pop, p, v);
          if (r.share > 0.02) { xs.push(100 * r.share); dem.push(p / 1000); ac.push(r.cost / 1000); }
        }
        var a = g[0].axes({ x: [0, 100], y: [0, 25], title: "Demand (blue) and the buyers' average cost (red), $ thousand",
                            xfmt: function (x) { return x.toFixed(0) + "% buy"; }, yfmt: function (y) { return "$" + y.toFixed(0) + "k"; } });
        a.line(xs, dem, { color: "#7EC8F5", width: 2.4 });
        a.line(xs, ac, { color: C.loss, width: 2.4 });
        var last = path[path.length - 1];
        var b = g[1].axes({ x: [0, 11], y: [0, 100], title: "Each year: share insured (blue), premium in $ hundreds (gold)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.line(ys, sh, { color: "#7EC8F5", width: 2.4 });
        b.line(ys, P.map(function (q) { return Math.min(100, q * 10 / 1.5); }), { color: "#F6C453", width: 2.4 });
        s.first = path[0]; s.last = last;
      },
      readout: function (v, s) {
        return [["first year: premium, share who buy", usd(s.first.P) + ", " + (100 * s.first.share).toFixed(0) + "% (they cost " + usd(s.first.cost) + ")"],
                ["where it settles: premium", usd(s.last.P)],
                ["where it settles: share insured", (100 * s.last.share).toFixed(0) + "%"],
                ["loss ratio at that premium", (100 * s.last.lr).toFixed(0) + "%"]];
      },
      note: "As in the film, with these defaults the first premium is about $7,750 and the market settles a little above $12,000 with about a third of the town insured; a $3,000 subsidy holds about three-quarters. The widget uses 2,000 evenly spaced people rather than the film's random 20,000, so its numbers differ slightly; the gold line is the premium scaled to fit (100 = $15,000). Every input is an assumption of the Works.",
    });
  };
})();
