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
})();
