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

  // Part 52: the Works' college (explainer/industry/works/university.py): a list price, need aid and merit aid.
  W.tuitionaid = function (el) {
    function ninv(p) { // Acklam's inverse normal
      var a = [-3.969683028665376e1, 2.209460984245205e2, -2.759285104469687e2, 1.383577518672690e2, -3.066479806614716e1, 2.506628277459239],
          b = [-5.447609879822406e1, 1.615858368580409e2, -1.556989798598866e2, 6.680131188771972e1, -1.328068155288572e1],
          c = [-7.784894002430293e-3, -3.223964580411365e-1, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783],
          d = [7.784695709041462e-3, 3.224671290700398e-1, 2.445134137142996, 3.754408661907416], q, r;
      if (p < 0.02425) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
      if (p > 1 - 0.02425) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
      q = p - 0.5; r = q * q;
      return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
    }
    // 3,000 evenly spaced applicants (the film draws 6,000 at random); every result is scaled to a class of the chosen size
    var N = 3000, MED = 90000, SIG = 0.75, V0 = 32000, LIFT = 0.30, POW = 0.55, COST = 38000, POOR = 60000, z = [], y = [], w = [], i;
    for (i = 0; i < N; i++) {
      z.push(ninv((i + 0.5) / N));
      y.push(MED * Math.exp(SIG * ninv((((i * 7919) % N) + 0.5) / N)));
      w.push(V0 * Math.exp(LIFT * z[i]) * Math.pow(y[i] / MED, POW));
    }
    function admit(L, need, merit, efc, places) {
      var seats = Math.round(places * N / 6000), net = [], will = [], k;
      for (k = 0; k < N; k++) {
        var p = L - need * Math.max(0, L - efc * y[k]) - merit * Math.max(0, z[k]);
        net.push(Math.max(0, p));
        if (w[k] >= net[k]) will.push(k);
      }
      will.sort(function (a, b) { return z[b] - z[a]; });
      var ch = will.slice(0, seats), n = ch.length, rev = 0, ab = 0, poor = 0, full = 0;
      ch.forEach(function (j) { rev += net[j]; ab += z[j]; if (y[j] < POOR) poor++; if (net[j] >= L - 1) full++; });
      var scale = 6000 / N;
      return { n: n * scale, rev: rev * scale, ability: n ? ab / n : 0, poor: n ? poor / n : 0, full: n ? full / n : 0,
               disc: n && L ? 1 - rev / (n * L) : 0, willing: will.length * scale, chosen: ch, net: net, surplus: (rev - n * COST) * scale };
    }
    function usd(x) { return "$" + Math.round(x).toLocaleString("en-US"); }
    QB.widget(el, {
      title: "Price a class: one price for everyone, or a list price and aid",
      sub: "Six thousand applicants differ in ability and family income; what a year at your college is worth to each rises with both. Set the list price, switch on need-based aid (which brings each family's price down to a share of its income) and add merit aid for ability. You fill your places with the ablest of those willing to pay.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "list", label: "List price ($ a year)", min: 20000, max: 90000, step: 2500, value: 70000, fmt: function (x) { return usd(x); } },
        { k: "need", label: "Need-based aid", min: 0, max: 1, step: 1, value: 1, fmt: function (x) { return x > 0.5 ? "on" : "off"; } },
        { k: "merit", label: "Merit aid ($ per s.d. of ability)", min: 0, max: 12000, step: 500, value: 0, fmt: function (x) { return usd(x); } },
        { k: "efc", label: "Families are expected to pay (share of income)", min: 0.2, max: 0.6, step: 0.05, value: 0.5, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "places", label: "Places in the class", min: 500, max: 2000, step: 100, value: 1000, fmt: function (x) { return x.toFixed(0); } },
      ],
      draw: function (g, v, s) {
        var r = admit(v.list, v.need, v.merit, v.efc, v.places), fx = [], fy = [];
        for (var p = 15000; p <= 60000; p += 2500) { var f = admit(p, 0, 0, v.efc, v.places); fx.push(f.ability); fy.push(f.rev / 1e6); }
        var a = g[0].axes({ x: [0.6, 1.6], y: [0, 100], title: "Revenue ($m) against the class's ability: one price for all (grey), yours (gold)",
                            xfmt: function (x) { return x.toFixed(1) + " s.d."; }, yfmt: function (y) { return "$" + y.toFixed(0) + "m"; } });
        a.line(fx, fy, { color: C.muted || "#8b98a9", width: 2.2 });
        a.dots([r.ability], [r.rev / 1e6], { color: "#F6C453", r: 6 });
        var xs = [], ys = [], cols = [];
        r.chosen.forEach(function (j, k) { if (k % 2 === 0) { xs.push(Math.min(400, y[j] / 1000)); ys.push(r.net[j] / 1000); cols.push(y[j] < POOR ? "#7BD88F" : "#7EC8F5"); } });
        var b = g[1].axes({ x: [0, 400], y: [0, 100], title: "Each admitted student: family income ($k) and the price they pay ($k)",
                            xfmt: function (x) { return "$" + x.toFixed(0) + "k"; }, yfmt: function (y) { return "$" + y.toFixed(0) + "k"; } });
        b.dots(xs, ys, { color: function (i) { return cols[i]; }, r: 2.2, alpha: 0.8 });
        b.hline(v.list / 1000, { color: C.loss });
        b.hline(COST / 1000, { color: "#F6C453" });
        b.text(395, v.list / 1000, "list price", { align: "right", dy: -9, color: C.loss, bg: true });
        b.text(395, COST / 1000, "cost a student", { align: "right", dy: 9, color: "#F6C453", bg: true });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["revenue from tuition", "$" + (r.rev / 1e6).toFixed(1) + "m (" + Math.round(r.n) + " students)"],
                ["the class's average ability", r.ability.toFixed(2) + " s.d. above the applicants' mean"],
                ["from families under $60,000", (100 * r.poor).toFixed(0) + "%"],
                ["average discount; pay the full list", (100 * r.disc).toFixed(0) + "%; " + (100 * r.full).toFixed(0) + "%"],
                ["tuition less the cost of teaching", (r.surplus < 0 ? "-$" : "$") + Math.abs(r.surplus / 1e6).toFixed(1) + "m"]];
      },
      note: "As in the film, a $70,000 list with need-based aid brings in about $40m with a strong class, about two-fifths of it from families under $60,000, at an average discount of about 44%; adding merit aid buys a slightly abler class for a few million dollars. The widget uses 3,000 evenly spaced applicants rather than the film's random 6,000, so its numbers differ slightly. Every input is an assumption of the Works.",
    });
  };

  // Part 53: the Works' partnership (explainer/industry/works/partnership.py): hire, promote, and watch profit per partner.
  W.pyramid = function (el) {
    var B = { hires: 82, years: 8, stay: 0.85, promote: 0.19, retire: 0.05, hours: 1900, rate0: 450, step: 40, prate: 1100,
              phours: 0.75, pay0: 250000, pstep: 25000, overhead: 330000, demand0: 0.85, cap: 0.92 };
    function cohorts(h) { var c = [], k; for (k = 0; k < B.years; k++) c.push(h * Math.pow(B.stay, k)); return c; }
    function capacity(co, p) { var a = 0; co.forEach(function (n) { a += n; }); return B.hours * (a + B.phours * p); }
    function accounts(co, p, demand, rateUp) {
      var cap = capacity(co, p), util = Math.min(B.cap, demand / cap), bill = 0, sal = 0, a = 0;
      co.forEach(function (n, k) { bill += n * B.hours * (B.rate0 + B.step * k) * rateUp; sal += n * (B.pay0 + B.pstep * k); a += n; });
      bill += p * B.hours * B.phours * B.prate * rateUp;
      var rev = util * bill, cost = sal + (a + p) * B.overhead, prof = rev - cost;
      return { assoc: a, partners: p, util: util, revenue: rev, profit: prof, ppp: p ? prof / p : 0, lev: p ? a / p : 0 };
    }
    function run(v, years) {
      var co = cohorts(B.hires), p = B.promote * co[B.years - 1] / B.retire, d0 = B.demand0 * capacity(co, p), out = [];
      out.push(accounts(co, p, d0, 1));
      for (var t = 1; t <= years; t++) {
        var made = v.promote * co[B.years - 1];
        co = [v.hires].concat(co.slice(0, B.years - 1).map(function (n) { return n * B.stay; }));
        p = p * (1 - B.retire) + made;
        out.push(accounts(co, p, d0 * Math.pow(1 + v.growth, t), Math.pow(1 + v.rate, t)));
      }
      return { path: out, co: co, p: p };
    }
    function m(x) { return "$" + (x / 1e6).toFixed(2) + "m"; }
    QB.widget(el, {
      title: "Staff a pyramid: how many to hire, how many to make partner",
      sub: "The Works' law firm starts in its steady state: about 400 associates and 100 partners. Each year you choose how many new lawyers to hire and what share of those who reach their eighth year to make partner; the rest leave. Clients' demand grows at the rate you set, and rates can rise. Profit is shared by the partners.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "hires", label: "New associates hired a year", min: 20, max: 160, step: 2, value: 82, fmt: function (x) { return x.toFixed(0); } },
        { k: "promote", label: "Share of final-year associates made partner", min: 0.05, max: 0.8, step: 0.01, value: 0.19, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "growth", label: "Growth of clients' demand a year", min: -0.05, max: 0.08, step: 0.005, value: 0.02, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "rate", label: "Rise in hourly rates a year (above pay)", min: 0, max: 0.05, step: 0.005, value: 0, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v, 10), base = run({ hires: B.hires, promote: B.promote, growth: v.growth, rate: v.rate }, 10);
        var ys = [], pp = [], bp = [], ut = [];
        r.path.forEach(function (a, i) { ys.push(i); pp.push(a.ppp / 1e6); bp.push(base.path[i].ppp / 1e6); ut.push(100 * a.util); });
        var a = g[0].axes({ x: [0, 10], y: [0, 4], title: "Profit per partner, $m: your policy (gold) against the steady firm (grey)",
                            xfmt: function (x) { return "yr " + x.toFixed(0); }, yfmt: function (y) { return "$" + y.toFixed(1) + "m"; } });
        a.line(ys, bp, { color: C.muted || "#8b98a9", width: 2 });
        a.line(ys, pp, { color: "#F6C453", width: 2.6 });
        var rows = r.co.slice().concat([r.p]), xs = [], hs = [];
        rows.forEach(function (n, i) { xs.push(i); hs.push(n); });
        var b = g[1].axes({ x: [-0.6, B.years + 0.6], y: [0, 200], title: "The pyramid in year 10: associates by year (blue), partners (gold)",
                            xfmt: function (x) { return x < B.years ? "yr " + (x + 1).toFixed(0) : "partners"; }, yfmt: function (y) { return y.toFixed(0); } });
        b.bars(xs, hs, 0.7, { color: function (i) { return i === B.years ? "#F6C453" : "#7EC8F5"; } });
        s.r = r; s.last = r.path[10];
      },
      readout: function (v, s) {
        var L = s.last, odds = Math.pow(B.stay, B.years - 1) * v.promote;
        return [["year 10: partners and associates", L.partners.toFixed(0) + " and " + L.assoc.toFixed(0) + " (" + L.lev.toFixed(1) + " per partner)"],
                ["share of lawyers' hours clients use", (100 * L.util).toFixed(0) + "%"],
                ["profit per partner, year 10", m(L.ppp)],
                ["a new hire's odds of partnership", (100 * odds).toFixed(1) + "%"]];
      },
      note: "As in the film, with the defaults profit per partner rises from about $2.0m to $2.4m as demand fills the firm's spare hours; promoting 60% dilutes it and hiring 120 a year leaves lawyers idle. The ceiling on utilization is 92% of target hours. Every input is an assumption of the Works.",
    });
  };

  // Part 54: the Works' fixed-price bid (explainer/industry/works/services.py): the winner's curse.
  W.fixedbid = function (el) {
    var N = 4000, MAXB = 8;
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    var r = rng(54), Z = [];   // standard normal draws, one row of MAXB per contract (Box-Muller)
    for (var i = 0; i < N; i++) { var row = []; for (var k = 0; k < MAXB; k++) { var u = Math.max(r(), 1e-12), v = r();
      row.push(Math.sqrt(-2 * Math.log(u)) * Math.cos(6.283185307 * v)); } Z.push(row); }
    function play(m, rv, sg, nb) {
      var won = 0, mar = 0, loss = 0, prof = 0, hist = [];
      for (var i = 0; i < N; i++) {
        var best = Infinity, who = -1;
        for (var k = 0; k < nb; k++) { var est = Math.exp(-sg * sg / 2 + sg * Z[i][k]);
          var b = est * (1 + (k === 0 ? m : rv)); if (b < best) { best = b; who = k; } }
        if (who === 0) { var mg = (best - 1) / best; won++; mar += mg; if (mg < 0) loss++; prof += best - 1; hist.push(mg); }
      }
      return { win: won / N, margin: won ? mar / won : 0, loss: won ? loss / won : 0, profit: prof / N, hist: hist };
    }
    function pct(x, d) { return (100 * x).toFixed(d === undefined ? 0 : d) + "%"; }
    QB.widget(el, {
      title: "Bid a fixed price for work you can only roughly measure",
      sub: "A project's true cost is 1 (say $5m). You and your rivals each estimate it with an error, unbiased on average, add a markup and bid; the lowest bid wins and pays the true cost. Choose your markup, your rivals' markup, how vague the work is and how many firms bid.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "m", label: "Your markup", min: 0, max: 1, step: 0.05, value: 0.3, fmt: function (x) { return pct(x); } },
        { k: "rv", label: "Each rival's markup", min: 0, max: 0.8, step: 0.05, value: 0.3, fmt: function (x) { return pct(x); } },
        { k: "sg", label: "How far off estimates are (spread)", min: 0.05, max: 0.45, step: 0.05, value: 0.2, fmt: function (x) { return pct(x); } },
        { k: "nb", label: "Firms bidding, you included", min: 1, max: 8, step: 1, value: 4, fmt: function (x) { return x.toFixed(0); } },
      ],
      draw: function (g, v, s) {
        var res = play(v.m, v.rv, v.sg, v.nb), xs = [], wr = [], pr = [];
        for (var m = 0; m <= 1.0001; m += 0.05) { var q = play(m, v.rv, v.sg, v.nb); xs.push(100 * m); wr.push(100 * q.win); pr.push(1000 * q.profit); }
        var a = g[0].axes({ x: [0, 100], y: [-30, 100], title: "Your markup: contracts won, % (blue); profit per bid, $k on a $1m job (gold)",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return y.toFixed(0); } });
        a.hline(0);
        a.line(xs, wr, { color: "#7EC8F5", width: 2.4 });
        a.line(xs, pr, { color: "#F6C453", width: 2.4 });
        a.vline(100 * v.m, { color: "#FF8FB1" });
        var bins = [], centers = [], lo = -0.6, w = 0.05;
        for (var b = 0; b < 20; b++) { bins.push(0); centers.push(100 * (lo + (b + 0.5) * w)); }
        res.hist.forEach(function (mg) { var j = Math.floor((mg - lo) / w); if (j >= 0 && j < 20) bins[j]++; });
        var mx = Math.max.apply(null, bins.concat([1]));
        var c = g[1].axes({ x: [-60, 40], y: [0, mx * 1.1], title: "Your margin on the contracts you win (red: losses)",
                            xfmt: function (x) { return x.toFixed(0) + "%"; }, yfmt: function (y) { return y.toFixed(0); } });
        c.bars(centers, bins, 100 * w * 0.9, { color: function (i) { return centers[i] < 0 ? "#E8554E" : "#7BD88F"; } });
        c.vline(100 * v.m / (1 + v.m), { color: "#F6C453" });
        s.res = res;
      },
      readout: function (v, s) {
        var q = s.res;
        return [["contracts you win", pct(q.win)], ["your average margin on them", pct(q.margin, 1) + " (planned " + pct(v.m / (1 + v.m), 1) + ")"],
                ["wins that lose money", pct(q.loss)], ["expected profit per bid", pct(q.profit, 1) + " of the true cost"]];
      },
      note: "As in the film, with four firms all adding 30% to estimates that are off by about 20%, you win a quarter of the contracts but keep under 3% on them, and more than a third of your wins lose money; a 40% markup earns the most per bid. The widget uses 4,000 contracts rather than the film's 20,000. Every input is an assumption of the Works.",
    });
  };
  W.commissioner = function (el) {
    // the Works' league (explainer/industry/works/league.py): thirty clubs, biggest market first
    var M = [416.9, 335.4, 298.1, 273.6, 255.1, 240.2, 227.6, 216.7, 207.1, 198.3, 190.3, 182.9, 175.9, 169.3, 163.0, 157.0,
             151.2, 145.5, 140.0, 134.5, 129.1, 123.6, 118.1, 112.5, 106.6, 100.4, 93.6, 85.9, 76.3, 61.4];
    var N = M.length, TV = 100 * N, PULL = 0.8, OPS = 0.5, GAMES = 82, DROP = 3;
    function dropChance(w) { var cut = (DROP + 0.5) / N; cut = 0.5 - (0.5 - cut) * 0.55; return 1 / (1 + Math.exp((w - cut) / 0.035)); }
    function winp(t) { var w = []; for (var i = 0; i < N; i++) { var s = 0; for (var j = 0; j < N; j++) if (j !== i) s += t[i] / (t[i] + t[j]);
      w.push(s / (N - 1)); } return w; }
    function accounts(t, v) {
      var w = winp(t), loc = [], tot = 0, out = { w: w, rev: [], pay: [], prof: [] };
      for (var i = 0; i < N; i++) { loc.push(M[i] * Math.pow(2 * w[i], PULL)); tot += loc[i]; }
      var eq = 1 - v.merit, sw = N / 2;
      for (i = 0; i < N; i++) {
        var rev = (1 - v.share) * loc[i] + v.share * tot / N + TV * (eq / N + (1 - eq) * w[i] / sw);
        var risk = v.rel * dropChance(w[i]);
        out.rev.push(rev); out.pay.push(t[i]); out.prof.push(rev - t[i] - risk - OPS * (M[i] + TV / N));
      }
      return out;
    }
    function solve(v) {
      var cap = v.cap >= 300 ? 4000 : v.cap, lo = Math.max(v.floor, 1e-3), hi = Math.max(cap, lo * 1.0001), t = [], i, j, k;
      for (i = 0; i < N; i++) t.push(Math.min(hi, Math.max(lo, PULL * M[i] / 2)));
      for (var it = 0; it < 120; it++) {
        var moved = 0;
        for (i = 0; i < N; i++) {
          // everything club i's profit needs, given the others' talent: S[j] = sum over k != i, j of t_j / (t_j + t_k)
          var S = [], base = [];
          for (j = 0; j < N; j++) { if (j === i) { S.push(0); continue; } var s = 0;
            for (k = 0; k < N; k++) if (k !== j && k !== i) s += t[j] / (t[j] + t[k]); S.push(s); }
          var prof = function (x) {
            var wi = 0, tot = 0, wj;
            for (j = 0; j < N; j++) { if (j === i) continue; wi += x / (x + t[j]); wj = (S[j] + t[j] / (t[j] + x)) / (N - 1);
              tot += M[j] * Math.pow(2 * wj, PULL); }
            wi /= (N - 1); var li = M[i] * Math.pow(2 * wi, PULL); tot += li;
            var rev = (1 - v.share) * li + v.share * tot / N + TV * ((1 - v.merit) / N + v.merit * wi / (N / 2));
            return rev - x - v.rel * dropChance(wi) - OPS * (M[i] + TV / N);
          };
          var a = lo, b = hi, g = 0.381966, c = a + g * (b - a), d = b - g * (b - a), fc = prof(c), fd = prof(d);
          for (var q = 0; q < 60 && b - a > 1e-3; q++) {
            if (fc > fd) { b = d; d = c; fd = fc; c = a + g * (b - a); fc = prof(c); } else { a = c; c = d; fc = fd; d = b - g * (b - a); fd = prof(d); }
          }
          var x = (a + b) / 2;
          if (v.goal >= 0.5 && prof(hi) < 0 && prof(x) > 0) {          // spend until the money runs out
            var u = x, h = hi; for (q = 0; q < 50; q++) { var mid = (u + h) / 2; if (prof(mid) >= 0) u = mid; else h = mid; } x = u;
          } else if (v.goal >= 0.5 && prof(hi) >= 0) { x = hi; }
          var nx = 0.5 * t[i] + 0.5 * x; moved = Math.max(moved, Math.abs(nx - t[i])); t[i] = nx;
        }
        if (moved < 1e-3) break;
      }
      return t;
    }
    function sd(a) { var m = 0; a.forEach(function (x) { m += x; }); m /= a.length; var s = 0; a.forEach(function (x) { s += (x - m) * (x - m); });
      return Math.sqrt(s / a.length); }
    var cache = {};
    function run(v) {
      var key = [v.share, v.merit, v.cap, v.floor, v.goal, v.rel].join("|");
      if (!cache[key]) { var t = solve(v), a = accounts(t, v), rev = 0, pay = 0, prof = 0, losers = 0;
        for (var i = 0; i < N; i++) { rev += a.rev[i]; pay += a.pay[i]; prof += a.prof[i]; if (a.prof[i] < -0.5) losers++; }
        cache[key] = { a: a, ns: sd(a.w) / (0.5 / Math.sqrt(GAMES)), share: pay / rev, pay: pay, prof: prof, losers: losers }; }
      return cache[key];
    }
    function m0(x) { return (x < 0 ? "-$" : "$") + Math.abs(x).toLocaleString("en-US", { maximumFractionDigits: 0 }) + "m"; }
    QB.widget(el, {
      title: "Be the commissioner of a thirty-club league",
      sub: "Thirty clubs in markets from $61m to $417m a season (local revenue at a .500 record) share a $100m-a-club television deal. Each owner buys the talent that is best for it given what every other owner does. Choose the league's rules and watch the table, the players' pay and the owners' profits.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "share", label: "Share of local revenue pooled and split equally", min: 0, max: 0.6, step: 0.05, value: 0, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "merit", label: "Share of the TV money paid by winning percentage", min: 0, max: 1, step: 0.1, value: 0, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "cap", label: "Payroll cap ($300m means none)", min: 40, max: 300, step: 10, value: 300, fmt: function (x) { return x >= 300 ? "none" : "$" + x.toFixed(0) + "m"; } },
        { k: "floor", label: "Payroll floor", min: 0, max: 120, step: 10, value: 0, fmt: function (x) { return "$" + x.toFixed(0) + "m"; } },
        { k: "goal", label: "Owners spend every dollar to win (0 no, 1 yes)", min: 0, max: 1, step: 1, value: 0, fmt: function (x) { return x >= 0.5 ? "yes" : "no"; } },
        { k: "rel", label: "Relegation: what a club in the bottom three loses", min: 0, max: 300, step: 25, value: 0, fmt: function (x) { return "$" + x.toFixed(0) + "m"; } },
      ],
      draw: function (g, v, s) {
        if (v.floor > v.cap && v.cap < 300) v.floor = v.cap;
        var r = run(v), xs = [];
        for (var i = 0; i < N; i++) xs.push(i + 1);
        var a = g[0].axes({ x: [0, N + 1], y: [0, 1], title: "Winning percentage, biggest market on the left",
                            xfmt: function (x) { return x.toFixed(0); }, yfmt: function (y) { return y.toFixed(2); } });
        a.hline(0.5);
        a.bars(xs, r.a.w, 0.75, { color: function (i) { return i < 5 ? "#F2A65A" : i > 24 ? "#9FE0D0" : "#7EC8F5"; } });
        var lo = Math.min.apply(null, r.a.prof.concat([0])), hi = Math.max.apply(null, r.a.prof.concat([10]));
        var c = g[1].axes({ x: [0, N + 1], y: [lo * 1.1, hi * 1.1], title: "Each club's profit, $m a season (expected, after relegation risk)",
                            xfmt: function (x) { return x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        c.hline(0);
        c.bars(xs, r.a.prof, 0.75, { color: function (i) { return r.a.prof[i] < 0 ? "#E8554E" : "#7BD88F"; } });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["spread of records over pure luck's (Noll-Scully)", r.ns.toFixed(2)], ["players' pay, share of revenue", (100 * r.share).toFixed(0) + "%"],
                ["the league's profit a season", m0(r.prof)], ["clubs expecting a loss", r.losers.toFixed(0) + " of 30"],
                ["biggest and smallest club's profit", m0(r.a.prof[0]) + " and " + m0(r.a.prof[N - 1])]];
      },
      note: "As in the film: with no rules the records spread about 1.8 times as much as luck's; pooling 40% of local revenue leaves that almost unchanged while payrolls fall by two-fifths and profits rise; a $100m cap with a $70m floor brings it near 0.6; owners who spend to win pay players about half of revenue and make nothing, and relegation pushes the clubs near the bottom into losses. Every input is an assumption of the Works.",
    });
  };
  W.buydown = function (el) {
    // the Works' four technologies (explainer/industry/works/transition.py; this series' assumptions)
    var T = [{ name: "offshore wind", cost: 3500, target: 2800, cum: 85, rate: 0.10, color: "#4FA3D9" },
             { name: "grid batteries", cost: 250, target: 190, cum: 1500, rate: 0.18, color: "#7BD88F" },
             { name: "electrolysers", cost: 2000, target: 500, cum: 3, rate: 0.18, color: "#9FE0D0" },
             { name: "small reactors", cost: 10000, target: 6000, cum: 0.5, rate: 0.08, color: "#B58CFF" }];
    function b(t, k) { var r = t.rate * k; return r > 0 ? -Math.log(1 - r) / Math.LN2 : 0; }
    function costAt(t, k, q) { return t.cost * Math.pow(q / t.cum, -b(t, k)); }
    function parity(t, k) { var bb = b(t, k); if (t.cost <= t.target) return t.cum; if (bb === 0) return Infinity;
      return t.cum * Math.pow(t.cost / t.target, 1 / bb); }
    function area(t, k, q1) { var q0 = t.cum, bb = b(t, k); if (q1 <= q0) return 0;
      var integ = Math.abs(bb - 1) < 1e-12 ? t.cost * q0 * Math.log(q1 / q0) : t.cost * Math.pow(q0, bb) * (Math.pow(q1, 1 - bb) - Math.pow(q0, 1 - bb)) / (1 - bb);
      return (integ - t.target * (q1 - q0)) * 1e-3; }
    function buydown(t, k) { var q = parity(t, k); return isFinite(q) ? area(t, k, q) : Infinity; }
    function spend(t, k, money) {
      var need = buydown(t, k);
      if (money >= need) return { parity: true, cost: t.target, share: 1, left: money - need, need: need };
      var lo = t.cum, hi = t.cum * 2;
      while (area(t, k, hi) < money && hi < 1e15) hi *= 2;
      for (var i = 0; i < 100; i++) { var mid = (lo + hi) / 2; if (area(t, k, mid) < money) lo = mid; else hi = mid; }
      var c = costAt(t, k, (lo + hi) / 2);
      return { parity: false, cost: c, share: (t.cost - c) / (t.cost - t.target), left: 0, need: need };
    }
    function bn(x) { return isFinite(x) ? "$" + x.toFixed(1) + "bn" : "no limit"; }
    QB.widget(el, {
      title: "Buy four technologies down their learning curves",
      sub: "Each technology costs more than the price at which it could compete. A subsidy pays the gap on every unit until enough have been built for learning to close it. You have $100bn: share it out, and change how fast the technologies learn.",
      panels: 2, height: 290, weights: [1, 1],
      controls: [
        { k: "off", label: "Offshore wind ($bn)", min: 0, max: 100, step: 5, value: 25, fmt: function (x) { return "$" + x.toFixed(0) + "bn"; } },
        { k: "bat", label: "Grid batteries ($bn)", min: 0, max: 100, step: 5, value: 25, fmt: function (x) { return "$" + x.toFixed(0) + "bn"; } },
        { k: "ely", label: "Electrolysers ($bn)", min: 0, max: 100, step: 5, value: 25, fmt: function (x) { return "$" + x.toFixed(0) + "bn"; } },
        { k: "smr", label: "Small reactors ($bn)", min: 0, max: 100, step: 5, value: 25, fmt: function (x) { return "$" + x.toFixed(0) + "bn"; } },
        { k: "k", label: "Learning rates, times the Works' assumption", min: 0, max: 2, step: 0.1, value: 1, fmt: function (x) { return x.toFixed(1) + "x"; } },
      ],
      draw: function (g, v, s) {
        var money = [v.off, v.bat, v.ely, v.smr], res = T.map(function (t, i) { return spend(t, v.k, money[i]); });
        var xs = [1, 2, 3, 4];
        var a = g[0].axes({ x: [0.3, 4.7], y: [0, 100], title: "How far each gets towards competing unaided (%)",
                            xfmt: function (x) { var i = Math.round(x) - 1; return i >= 0 && i < 4 && Math.abs(x - Math.round(x)) < 0.01 ? T[i].name : ""; },
                            yfmt: function (y) { return y.toFixed(0) + "%"; } });
        a.bars(xs, res.map(function (r) { return 100 * Math.max(0, r.share); }), 0.6, { color: function (i) { return res[i].parity ? "#7BD88F" : T[i].color; } });
        var need = T.map(function (t) { return buydown(t, v.k); });
        var top = Math.max.apply(null, need.filter(isFinite).concat([100]));
        var c = g[1].axes({ x: [0.3, 4.7], y: [0, top * 1.1], title: "Money needed to reach parity ($bn; the line is your $100bn)",
                            xfmt: function (x) { var i = Math.round(x) - 1; return i >= 0 && i < 4 && Math.abs(x - Math.round(x)) < 0.01 ? T[i].name : ""; },
                            yfmt: function (y) { return y.toFixed(0); } });
        c.bars(xs, need.map(function (n) { return isFinite(n) ? n : top * 1.05; }), 0.6, { color: function (i) { return isFinite(need[i]) ? T[i].color : "#E8554E"; } });
        c.hline(100);
        s.res = res; s.need = need; s.total = money.reduce(function (p, q) { return p + q; }, 0);
      },
      readout: function (v, s) {
        var done = T.filter(function (t, i) { return s.res[i].parity; }).map(function (t) { return t.name; });
        var left = s.res.reduce(function (p, r) { return p + r.left; }, 0);
        return [["you have allocated", "$" + s.total.toFixed(0) + "bn" + (s.total > 100 ? " (over the $100bn budget)" : "")],
                ["reaching parity", done.length ? done.join(", ") : "none"],
                ["money left over after parity", "$" + left.toFixed(1) + "bn"],
                ["all four together would need", bn(s.need.reduce(function (p, q) { return p + q; }, 0))]];
      },
      note: "As in the film: the four buydowns total about $225bn; split evenly, none reaches parity; small reactors with batteries, or with offshore wind, or electrolysers alone, can be carried all the way. Set the learning rates to zero and nothing ever gets there. Every input is an assumption of the Works.",
    });
  };
})();
