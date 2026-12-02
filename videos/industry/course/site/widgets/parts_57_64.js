// Interactives for Parts 57-64.
(function () {
  "use strict";
  var C = QB.C, W = QB.W;

  // Part 57: the Works' supply web (explainer/industry/works/world.py), one chokepoint stopped.
  W.chokepoint = function (el) {
    // tier 0: the chokepoints and their share of their buyers' input (this series' assumptions)
    var CH = [{ name: "PA12 plant", share: 0.4 }, { name: "car-chip plant", share: 0.3 }, { name: "leading-edge fabs", share: 0.9 },
              { name: "rare-earth separation", share: 0.9 }, { name: "polysilicon plants", share: 0.8 },
              { name: "neon supplier", share: 0.5 }, { name: "EUV toolmaker", share: 1.0 }, { name: "shipping lane", share: 0.3 }];
    var FINAL = [{ name: "cars", value: 8.0, color: "#F2A65A" }, { name: "phones", value: 1.4, color: "#B58CFF" },
                 { name: "solar modules", value: 0.15, color: "#F6C453" }];
    var HORIZON = 360;
    function web(sk, kk) {
      // sk: the chokepoints' shares times this; kk: buyers' stock of chokepoint products times this
      var sh = {};
      CH.forEach(function (c) { sh[c.name] = Math.min(1, c.share * sk); });
      function S(sup, share, stock, sw, flex, buyer) { return { sup: sup, share: share, stock: buyer ? stock * kk : stock, sw: sw, flex: flex }; }
      var nodes = CH.map(function (c) { return { name: c.name, tier: 0, inputs: [] }; });
      nodes = nodes.concat([
        { name: "nylon fuel lines", tier: 1, inputs: [S("PA12 plant", sh["PA12 plant"], 10, 60, 0.6, 1)] },
        { name: "car chips", tier: 1, inputs: [S("car-chip plant", sh["car-chip plant"], 10, 120, 0.3, 1), S("neon supplier", sh["neon supplier"], 60, 60, 0.7, 1)] },
        { name: "leading-edge chips", tier: 1, inputs: [S("leading-edge fabs", sh["leading-edge fabs"], 20, 9999, 0, 1),
                                                     S("neon supplier", sh["neon supplier"], 60, 60, 0.7, 1),
                                                     S("EUV toolmaker", sh["EUV toolmaker"], 365, 9999, 0, 1)] },
        { name: "magnets", tier: 1, inputs: [S("rare-earth separation", sh["rare-earth separation"], 30, 180, 0.2, 1)] },
        { name: "solar wafers", tier: 1, inputs: [S("polysilicon plants", sh["polysilicon plants"], 15, 120, 0.3, 1)] },
        { name: "parts by sea", tier: 1, inputs: [S("shipping lane", sh["shipping lane"], 5, 14, 0.9, 1)] },
        { name: "cars", tier: 2, value: 8.0, final: true, inputs: [S("nylon fuel lines", 1, 5, 9999, 0), S("car chips", 1, 5, 9999, 0),
                                                                  S("magnets", 0.3, 10, 9999, 0), S("parts by sea", 1, 5, 9999, 0)] },
        { name: "phones", tier: 2, value: 1.4, final: true, inputs: [S("leading-edge chips", 1, 15, 9999, 0), S("parts by sea", 1, 10, 9999, 0)] },
        { name: "solar modules", tier: 2, value: 0.15, final: true, inputs: [S("solar wafers", 1, 10, 9999, 0), S("parts by sea", 1, 10, 9999, 0)] },
      ]);
      return nodes;
    }
    function simulate(nodes, shocked, days) {
      var stock = {}, shortd = {}, out = {}, lost = {}, t, i, j;
      nodes.forEach(function (n) {
        out[n.name] = [];
        if (n.final) lost[n.name] = 0;
        n.inputs.forEach(function (s) { stock[n.name + "|" + s.sup] = s.stock; shortd[n.name + "|" + s.sup] = 0; });
      });
      for (t = 0; t < HORIZON; t++) {
        var today = {};
        for (i = 0; i < nodes.length; i++) {
          var n = nodes[i];
          if (n.name === shocked && t < days) { today[n.name] = 0; continue; }
          var level = 1;
          for (j = 0; j < n.inputs.length; j++) {
            var s = n.inputs[j], key = n.name + "|" + s.sup;
            var supply = 1 - s.share * (1 - today[s.sup]);
            if (supply < 1) { shortd[key] += 1; if (shortd[key] > s.sw) supply += s.flex * (1 - supply); }
            var gap = 1 - supply;
            if (gap > 0 && stock[key] > 0) { var use = Math.min(gap, stock[key]); stock[key] -= use; supply += use; }
            else if (gap <= 0 && stock[key] < s.stock) stock[key] = Math.min(s.stock, stock[key] + 0.1);
            level = Math.min(level, supply);
          }
          today[n.name] = level;
        }
        nodes.forEach(function (n) { out[n.name].push(today[n.name]); if (n.final) lost[n.name] += n.value * (1 - today[n.name]); });
      }
      var total = 0, k;
      for (k in lost) total += lost[k];
      return { out: out, lost: lost, total: total };
    }
    function bn(x) { return "$" + (x < 10 ? x.toFixed(1) : x.toFixed(0)) + "bn"; }
    QB.widget(el, {
      title: "Pull a link out of the world's supply web",
      sub: "Eight chokepoints feed six industries, which feed the cars, phones and solar panels the world buys. Stop one for a while, change how much stock its buyers keep and how much of the market it holds, and see what is lost.",
      panels: 2, height: 300, weights: [1.15, 1],
      controls: [
        { k: "c", label: "Chokepoint to stop", min: 0, max: 7, step: 1, value: 0, fmt: function (x) { return CH[Math.round(x)].name; } },
        { k: "d", label: "Outage (days)", min: 0, max: 240, step: 10, value: 90, fmt: function (x) { return x.toFixed(0) + " days"; } },
        { k: "kk", label: "Buyers' stock of its product, times the Works' assumption", min: 0, max: 4, step: 0.25, value: 1, fmt: function (x) { return x.toFixed(2) + "x"; } },
        { k: "sk", label: "Its share of the market, times the Works' assumption", min: 0.25, max: 2.5, step: 0.25, value: 1, fmt: function (x) { return x.toFixed(2) + "x"; } },
      ],
      draw: function (g, v, s) {
        var nodes = web(v.sk, v.kk), ci = Math.round(v.c), name = CH[ci].name;
        var r = simulate(nodes, name, v.d);
        var ts = [], t;
        for (t = 0; t <= 300; t++) ts.push(t);
        var a = g[0].axes({ x: [0, 300], y: [0, 105], title: "Output after " + name + " stops (% of normal), by day",
                            xfmt: function (x) { return "day " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0) + "%"; } });
        FINAL.forEach(function (f) { a.line(ts, ts.map(function (d) { return 100 * r.out[f.name][d]; }), { color: f.color, width: 2.4 }); });
        var all = CH.map(function (c) { return simulate(nodes, c.name, v.d).total; });
        var top = Math.max.apply(null, all.concat([20]));
        var xs = CH.map(function (c, i) { return i + 1; });
        var b = g[1].axes({ x: [0.3, 8.7], y: [0, top * 1.12], title: "Final goods lost, each chokepoint stopped in turn ($bn)",
                            xfmt: function (x) { var i = Math.round(x) - 1; return i >= 0 && i < 8 && Math.abs(x - Math.round(x)) < 0.01 ? String(i + 1) : ""; },
                            yfmt: function (y) { return y.toFixed(0); } });
        b.bars(xs, all, 0.6, { color: function (i) { return i === ci ? C.loss : "#5A6478"; } });
        s.r = r; s.all = all; s.name = name; s.ci = ci;
      },
      readout: function (v, s) {
        var worst = 0, i;
        for (i = 1; i < 8; i++) if (s.all[i] > s.all[worst]) worst = i;
        var short = s.r.out.cars.filter(function (x) { return x < 0.999; }).length;
        var order = s.all.map(function (x, i) { return i; }).sort(function (p, q) { return s.all[q] - s.all[p]; });
        return [["final goods lost when " + s.name + " stops", bn(s.r.total)],
                ["of which cars / phones / solar", bn(s.r.lost.cars) + " / " + bn(s.r.lost.phones) + " / " + bn(s.r.lost["solar modules"])],
                ["days cars were short", String(short)],
                ["its rank among the eight; the worst", (order.indexOf(s.ci) + 1) + " of 8; " + CH[worst].name + " (" + bn(s.all[worst]) + ")"],
                ["bars, left to right", CH.map(function (c, i) { return (i + 1) + " " + c.name; }).join(", ")]];
      },
      note: "As in the film: stopped for 90 days, the PA12 plant costs about $110bn of cars, the car-chip plant $96bn, the leading-edge fabs $64bn; neon, the EUV toolmaker and the sea lane cost nothing, because buyers hold months of neon, installed EUV tools keep working, and ships go round. Give the buyers four times the stock, or halve the chokepoints' shares, and the loss vanishes. Every input is an assumption of the Works.",
    });
  };
  // Part 58: the Works' group (explainer/industry/works/group.py): one pool of cash, four ways to allocate it.
  W.holding = function (el) {
    var U = [{ name: "soap brands", cap: 20, cy: 0.20, a: 0.10, s: 1.0, color: "#9FE0D0" },
             { name: "cloud", cap: 10, cy: 0.10, a: 0.30, s: 4.0, color: "#7EC8F5" },
             { name: "steel mill", cap: 15, cy: 0.12, a: 0.07, s: 2.0, color: "#9AA3B2" },
             { name: "drug lab", cap: 8, cy: 0.05, a: 0.25, s: 2.0, color: "#B58CFF" },
             { name: "hotels", cap: 10, cy: 0.10, a: 0.09, s: 3.0, color: "#F2A65A" }];
    var RULES = ["alone", "pick", "socialist", "empire"];
    var LABEL = { alone: "each standing alone", pick: "the group picks winners", socialist: "the group shares by size",
                  empire: "the group spends it all" };
    var COL = { alone: "#9AA3B2", pick: "#7BD88F", socialist: "#E8554E", empire: "#F2A65A" };
    var R = 0.08;
    function best(u, rate) { return u.a > rate ? u.s * Math.log(u.a / rate) : 0; }
    function created(u, inv) { return (u.a * u.s * (1 - Math.exp(-inv / u.s)) - R * inv) / R; }
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    function equalize(seen, money, floor) {
      function need(l) { var n = 0; for (var i = 0; i < U.length; i++) if (seen[i] > l) n += U[i].s * Math.log(seen[i] / l); return n; }
      var lam;
      if (need(floor) <= money) lam = floor;
      else { var lo = floor, hi = Math.max.apply(null, seen);
        for (var k = 0; k < 100; k++) { var mid = 0.5 * (lo + hi); if (need(mid) > money) lo = mid; else hi = mid; } lam = 0.5 * (lo + hi); }
      return { inv: seen.map(function (a, i) { return a > lam ? U[i].s * Math.log(a / lam) : 0; }), lam: lam };
    }
    function run(rule, w, head, noise) {
      var caps = U.map(function (u) { return u.cap; }), value = 0, paid = 0, borrowedAll = 0, tot = [0, 0, 0, 0, 0];
      var rand = rng(58), gauss = function () { var u1 = Math.max(rand(), 1e-12), u2 = rand(); return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); };
      for (var t = 0; t < 10; t++) {
        var cash = U.map(function (u, i) { return u.cy * caps[i]; }), inv, borrowed = 0, h = 0;
        if (rule === "alone") {
          inv = U.map(function (u, i) { var want = best(u, R); return cash[i] >= want ? want : Math.max(cash[i], best(u, R + w)); });
          inv.forEach(function (x, i) { borrowed += Math.max(0, x - cash[i]); });
        } else {
          h = head;
          var pool = Math.max(0, cash.reduce(function (p, q) { return p + q; }, 0) - head);
          var seen = U.map(function (u) { return noise > 0 ? u.a * Math.exp(noise * gauss()) : u.a; });
          if (rule === "socialist") { var tc = caps.reduce(function (p, q) { return p + q; }, 0); inv = caps.map(function (k) { return pool * k / tc; }); }
          else if (rule === "empire") inv = equalize(seen, pool, 1e-6).inv;
          else {
            var e = equalize(seen, pool, R); inv = e.inv;
            if (e.lam > R + w) { inv = inv.map(function (x, i) { return Math.max(x, seen[i] > R + w ? U[i].s * Math.log(seen[i] / (R + w)) : 0); });
              borrowed = inv.reduce(function (p, q) { return p + q; }, 0) - pool; }
          }
        }
        var disc = Math.pow(1 + R, -(t + 1));
        inv.forEach(function (x, i) { value += created(U[i], x) * disc; tot[i] += x; });
        value -= h * disc;
        if (borrowed > 0) value -= w * borrowed / R * disc;
        paid += cash.reduce(function (p, q) { return p + q; }, 0) - h - inv.reduce(function (p, q) { return p + q; }, 0) + borrowed;
        borrowedAll += borrowed;
        caps = caps.map(function (k, i) { return k + inv[i]; });
      }
      return { value: value, invested: tot, paid: paid, borrowed: borrowedAll };
    }
    function bn(x) { return (x < -0.05 ? "-$" : "$") + Math.abs(x).toFixed(1) + "bn"; }
    QB.widget(el, {
      title: "Run a group: one pool of cash, five businesses",
      sub: "Soap brands with cash and few projects, a cloud business with projects and little cash, a steel mill, a drug lab and hotels. Choose how the head office allocates, what outside money costs a business standing alone, how well the head office knows its businesses, and what it costs.",
      panels: 2, height: 300, weights: [1, 1.2],
      controls: [
        { k: "rule", label: "How the group allocates", min: 0, max: 3, step: 1, value: 1, fmt: function (x) { return LABEL[RULES[Math.round(x)]]; } },
        { k: "w", label: "Premium on outside money, standing alone (points)", min: 0, max: 12, step: 1, value: 5, fmt: function (x) { return x.toFixed(0) + " points"; } },
        { k: "noise", label: "How badly the head office misreads returns", min: 0, max: 1.5, step: 0.25, value: 0, fmt: function (x) { return x === 0 ? "exactly right" : x.toFixed(2) + " log points"; } },
        { k: "head", label: "Head office cost ($bn a year)", min: 0, max: 1, step: 0.1, value: 0.2, fmt: function (x) { return "$" + x.toFixed(1) + "bn"; } },
      ],
      draw: function (g, v, s) {
        var w = v.w / 100, res = {};
        RULES.forEach(function (r) { res[r] = run(r, w, v.head, r === "pick" || r === "empire" ? v.noise : 0); });
        var rule = RULES[Math.round(v.rule)], xs = [1, 2, 3, 4];
        var vals = RULES.map(function (r) { return res[r].value; });
        var lo = Math.min(0, Math.min.apply(null, vals)), hi = Math.max.apply(null, vals.concat([10]));
        var a = g[0].axes({ x: [0.3, 4.7], y: [lo * 1.1, hi * 1.15], title: "Value created in ten years ($bn)",
                            xfmt: function (x) { var i = Math.round(x) - 1; return i >= 0 && i < 4 && Math.abs(x - Math.round(x)) < 0.01 ? RULES[i] : ""; },
                            yfmt: function (y) { return y.toFixed(0); } });
        a.bars(xs, vals, 0.6, { color: function (i) { return RULES[i] === rule ? COL[RULES[i]] : "#5A6478"; } });
        var b = g[1].axes({ x: [0.3, 5.7], y: [0, 80], title: "Invested over ten years ($bn): grey standing alone, colour " + rule,
                            xfmt: function (x) { var i = Math.round(x) - 1; return i >= 0 && i < 5 && Math.abs(x - Math.round(x)) < 0.01 ? U[i].name : ""; },
                            yfmt: function (y) { return y.toFixed(0); } });
        b.bars(U.map(function (u, i) { return i + 0.82; }), res.alone.invested, 0.32, { color: function () { return "#5A6478"; } });
        b.bars(U.map(function (u, i) { return i + 1.18; }), res[rule].invested, 0.32, { color: function (i) { return U[i].color; } });
        s.res = res; s.rule = rule;
      },
      readout: function (v, s) {
        var r = s.res[s.rule], al = s.res.alone;
        return [["value created, " + LABEL[s.rule], bn(r.value)],
                ["against each business standing alone", bn(al.value) + " (" + (r.value >= al.value ? "+" : "") + bn(r.value - al.value) + ")"],
                ["paid out to owners over ten years", bn(r.paid)],
                ["raised outside at the premium", bn(r.borrowed)]];
      },
      note: "As in the film, with a 5-point premium and a $0.2bn head office: standing alone creates about $39bn, picking winners $51bn, spending everything $46bn and sharing by size almost nothing. Set the premium to zero and the group adds nothing; blur the head office's view and picking winners falls below standing alone (the widget's random draws differ from the film's). Every input is an assumption of the Works.",
    });
  };
  W.shakeout = function (el) {
    // The Works' life cycle (explainer/industry/works/lifecycle.py), ported: demand on an S-curve, would-be entrants each
    // year, process improvement that pays more to bigger producers, exit after three years below cost or below the share
    // needed to keep dealers.
    var M = { years: 60, amax: 100, eps: 1.5, tmid: 18, tau: 5, c0: 1, sigma: 0.25, margin: 0.10, q0: 0.4, growth: 0.5,
              exitLoss: 0.10, exitYears: 3, floor: 0.3 };
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    function demand(t) { return M.amax / (1 + Math.exp(-(t - M.tmid) / M.tau)); }
    function price(t, total) { return total <= 0 ? 5 * M.c0 : Math.min(5 * M.c0, Math.pow(demand(t) / total, 1 / M.eps)); }
    function threshold(t, minShare) { return minShare * Math.min(1, Math.max(0, (t - M.tmid + 2 * M.tau) / (4 * M.tau))); }
    function industry(v, seed) {
      var rand = rng(seed), gauss = function () { var u1 = Math.max(rand(), 1e-12), u2 = rand(); return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); };
      var firms = [], n = [], ent = [], ex = [], ps = [], top = [];
      for (var t = 0; t < M.years; t++) {
        var live = firms.filter(function (f) { return f.alive; }), tot = live.reduce(function (a, f) { return a + f.q; }, 0);
        var pNow = price(t, tot), best = M.c0 * Math.pow(1 - v.spill, t), add = 0;
        for (var k = 0; k < v.pool; k++) {
          var c = best * Math.exp(M.sigma * gauss());
          if (pNow > c * (1 + M.margin) && M.q0 >= 0.5 * threshold(t, v.minShare) * tot) {
            firms.push({ c: c, q: M.q0, alive: true, entry: t, exit: null, bad: 0 }); add++;
          }
        }
        live = firms.filter(function (f) { return f.alive; });
        var before = live.length, total = live.reduce(function (a, f) { return a + f.q; }, 0), p = price(t, total), lo = M.floor * M.c0;
        live.forEach(function (f) {
          var m = (p - f.c) / p;
          f.q *= Math.max(0.3, 1 + M.growth * Math.max(-0.5, Math.min(0.5, m)));
          f.c = lo + (f.c - lo) * Math.exp(-v.learn * Math.log(1 + f.q));
          var losing = p < f.c * (1 - M.exitLoss) || f.q < threshold(t, v.minShare) * total;
          f.bad = losing ? f.bad + 1 : 0;
          if (f.bad >= M.exitYears) { f.alive = false; f.exit = t; }
        });
        var after = firms.filter(function (f) { return f.alive; });
        n.push(after.length); ent.push(add); ex.push(before - after.length); ps.push(p);
        var qs = after.map(function (f) { return f.q; }).sort(function (a, b) { return b - a; });
        var sq = qs.reduce(function (a, b) { return a + b; }, 0);
        top.push(sq > 0 ? qs.slice(0, 4).reduce(function (a, b) { return a + b; }, 0) / sq : 0);
      }
      var peak = 0; n.forEach(function (x, i) { if (x > n[peak]) peak = i; });
      return { n: n, ent: ent, ex: ex, price: ps, top: top, peak: n[peak], peakYear: peak, firms: firms };
    }
    QB.widget(el, {
      title: "Run a new industry: the rush and the shakeout",
      sub: "Each year some would-be producers look at the market and enter if they can make the product cheaply enough. Producers grow when the price beats their cost, and get cheaper faster the more they make. Change how much making more pays, how many try, how fast know-how spreads to newcomers, and the share a producer needs to keep dealers.",
      panels: 2, height: 300, weights: [1.3, 1],
      controls: [
        { k: "learn", label: "Process improvement per unit of log output", min: 0, max: 0.06, step: 0.005, value: 0.03, fmt: function (x) { return x.toFixed(3); } },
        { k: "pool", label: "Would-be entrants each year", min: 2, max: 16, step: 1, value: 8, fmt: function (x) { return x.toFixed(0); } },
        { k: "spill", label: "Yearly fall in a newcomer's best cost (know-how spreading)", min: 0, max: 0.04, step: 0.005, value: 0.01, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "minShare", label: "Share needed to keep dealers, once the market matures", min: 0, max: 0.08, step: 0.01, value: 0.04, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "seed", label: "Random draw", min: 1, max: 20, step: 1, value: 1, fmt: function (x) { return "draw " + x.toFixed(0); } },
      ],
      draw: function (g, v, s) {
        var r = industry(v, Math.round(v.seed)), ts = r.n.map(function (_, i) { return i; });
        var hi = Math.max(20, Math.max.apply(null, r.n) * 1.15);
        var a = g[0].axes({ x: [0, M.years - 1], y: [0, hi], title: "Producers, entries and exits a year", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(ts, r.n, { color: "#F6C453", width: 2.4 });
        a.line(ts, r.ent, { color: "#7BD88F", width: 1.6 });
        a.line(ts, r.ex, { color: "#E8554E", width: 1.6 });
        a.legend([["producers", "#F6C453"], ["entering", "#7BD88F"], ["leaving", "#E8554E"]], { pos: "tr" });
        var tot = [0, 0, 0, 0], alive = [0, 0, 0, 0], runs = [];
        for (var k = 1; k <= 20; k++) {
          var rr = k === Math.round(v.seed) ? r : industry(v, k);
          runs.push(rr);
          rr.firms.forEach(function (f) { if (f.entry < 20) { tot[Math.floor(f.entry / 5)]++; if (f.alive) alive[Math.floor(f.entry / 5)]++; } });
        }
        var rate = tot.map(function (x, i) { return x ? 100 * alive[i] / x : 0; });
        var b = g[1].axes({ x: [0.3, 4.7], y: [0, Math.max(20, Math.max.apply(null, rate) * 1.2)],
                            title: "Still producing at year 60, by entry years (20 draws)",
                            xfmt: function (x) { var i = Math.round(x) - 1; return Math.abs(x - Math.round(x)) < 0.01 && i >= 0 && i < 4 ? (5 * i) + "-" + (5 * i + 4) : ""; },
                            yfmt: function (y) { return y.toFixed(0) + "%"; } });
        b.bars([1, 2, 3, 4], rate, 0.6, { color: function (i) { return rate[i] >= 5 ? "#7BD88F" : "#E8554E"; } });
        s.r = r; s.rate = rate;
        s.avgPeak = runs.reduce(function (p, q) { return p + q.peak; }, 0) / runs.length;
        s.avgLeft = runs.reduce(function (p, q) { return p + q.n[M.years - 1]; }, 0) / runs.length;
      },
      readout: function (v, s) {
        var r = s.r, last = M.years - 1;
        return [["this draw: peak producers", r.peak + " in year " + r.peakYear],
                ["left at year 60; the four largest's share", r.n[last] + "; " + (100 * r.top[last]).toFixed(0) + "%"],
                ["price at year 60 (1 = a first entrant's cost)", r.price[last].toFixed(2)],
                ["20 draws: average peak / average left", s.avgPeak.toFixed(0) + " / " + s.avgLeft.toFixed(1)]];
      },
      note: "With the film's settings the Works' industry rises to about fifty producers in its mid-teens and shakes out to a handful, and entrants of the first five years survive several times as often as later ones (this widget's random draws differ from the film's). Set process improvement to zero and entering early stops paying; raise the know-how that spreads to newcomers and late entrants do better; set the dealer share to zero and the shakeout comes later and from the price alone. Every input is an assumption of the Works.",
    });
  };
  W.harvest = function (el) {
    // The Works' decline (explainer/industry/works/decline.py), ported: a business whose revenue falls every year,
    // run as usual, harvested, with a successor bet, or sold to a consolidator that can cut deeper.
    var B = { revenue: 1.0, margin: 0.45, fixed: 0.25, floor: 0.35, salvage: 0.10, rate: 0.08, years: 60 };
    function path(v, harvest, extra, mult) {
      var prof = [], close = B.years;
      for (var t = 0; t < B.years; t++) {
        var r = B.revenue * Math.pow(1 - v.decline - extra, t);
        var f = B.fixed * mult * (harvest ? Math.max(B.floor, Math.pow(1 - v.cut, t)) : 1);
        var p = B.margin * r - f;
        if (p < 0) { close = t; break; }
        prof.push(p);
      }
      var pv = 0; prof.forEach(function (p, t) { pv += p / Math.pow(1 + B.rate, t + 1); });
      var bill = (v.liability - B.salvage) / Math.pow(1 + B.rate, close + 1);
      return { profit: prof, close: close, value: pv - bill };
    }
    function reinvest(v) {
      var spend = 0.10, yrs = 4, start = 0.15, growth = 0.15, margin = 0.25, mature = 15, cannibal = 0.03;
      var hit = path(v, true, cannibal, 1), miss = path(v, true, 0, 1), pvSpend = 0, pvNew = 0;
      for (var t = 0; t < yrs; t++) pvSpend += spend / Math.pow(1 + B.rate, t + 1);
      for (t = yrs; t < B.years; t++) pvNew += margin * start * Math.pow(1 + growth, Math.min(t - yrs, mature)) / Math.pow(1 + B.rate, t + 1);
      var win = hit.value + pvNew - pvSpend, lose = miss.value - pvSpend;
      return { value: v.p * win + (1 - v.p) * lose, win: win, lose: lose };
    }
    function bn(x) { return (x < 0 ? "-$" : "$") + Math.abs(x).toFixed(2) + "bn"; }
    var NAMES = ["as usual", "harvest", "reinvest", "sell"], COL = ["#9AA3B2", "#F2A65A", "#B58CFF", "#7BD88F"];
    QB.widget(el, {
      title: "Run a shrinking business: harvest, reinvest or sell",
      sub: "A business with $1bn of revenue, 45 cents of each dollar left after variable costs and $250m of fixed costs. Its market shrinks every year. Choose how fast, how much of the fixed costs a harvester can cut each year, what is owed when it closes, the odds that a successor product works, and how much lower a consolidator's costs would be.",
      panels: 2, height: 300, weights: [1.2, 1],
      controls: [
        { k: "decline", label: "Yearly fall in revenue", min: 0.02, max: 0.20, step: 0.01, value: 0.08, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "cut", label: "Fixed costs a harvester cuts each year", min: 0, max: 0.12, step: 0.01, value: 0.06, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "liability", label: "Pensions and clean-up due at closure", min: 0, max: 1.5, step: 0.1, value: 0.5, fmt: function (x) { return "$" + x.toFixed(1) + "bn"; } },
        { k: "p", label: "Chance the successor works", min: 0, max: 0.8, step: 0.05, value: 0.35, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "buyer", label: "How much lower a consolidator's fixed costs are", min: 0, max: 0.5, step: 0.05, value: 0.25, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
      ],
      draw: function (g, v, s) {
        var u = path(v, false, 0, 1), h = path(v, true, 0, 1), rv = reinvest(v), buyer = path(v, true, 0, 1 - v.buyer);
        var sell = h.value + 0.5 * (buyer.value - h.value);
        var horizon = Math.max(10, Math.min(B.years, h.close + 3));
        var a = g[0].axes({ x: [0, horizon], y: [0, 250], title: "Profit a year ($ million)", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(u.profit.map(function (_, t) { return t; }), u.profit.map(function (p) { return 1000 * p; }), { color: COL[0], width: 2.2 });
        a.line(h.profit.map(function (_, t) { return t; }), h.profit.map(function (p) { return 1000 * p; }), { color: COL[1], width: 2.4 });
        a.legend([["run as usual: closes in year " + u.close, COL[0]], ["harvested: closes in year " + h.close, COL[1]]], { pos: "tr" });
        var vals = [u.value, h.value, rv.value, sell];
        var lo = Math.min(0, Math.min.apply(null, vals)), hi = Math.max(0.5, Math.max.apply(null, vals));
        var b = g[1].axes({ x: [0.3, 4.7], y: [lo * 1.15, hi * 1.15], title: "Worth today ($bn), by choice",
                            xfmt: function (x) { var i = Math.round(x) - 1; return Math.abs(x - Math.round(x)) < 0.01 && i >= 0 && i < 4 ? NAMES[i] : ""; },
                            yfmt: function (y) { return y.toFixed(1); } });
        b.bars([1, 2, 3, 4], vals, 0.6, { color: function (i) { return COL[i]; } });
        b.hline(0, { color: "#9AA3B2" });
        s.u = u; s.h = h; s.rv = rv; s.sell = sell; s.buyer = buyer;
      },
      readout: function (v, s) {
        var best = [["run as usual", s.u.value], ["harvest", s.h.value], ["reinvest", s.rv.value], ["sell", s.sell]]
          .sort(function (x, y) { return y[1] - x[1]; })[0][0];
        return [["run as usual / harvested", bn(s.u.value) + " / " + bn(s.h.value)],
                ["successor bet: works / fails / expected", bn(s.rv.win) + " / " + bn(s.rv.lose) + " / " + bn(s.rv.value)],
                ["to a consolidator / the price at half the gain", bn(s.buyer.value) + " / " + bn(s.sell)],
                ["the best choice here", best]];
      },
      note: "With the film's settings the business is worth about $0.40bn run as usual, $0.94bn harvested, $0.98bn with the successor bet and $1.17bn sold. Make the decline faster and the successor bet gains on harvesting; raise the bill at closure and every choice falls by the bill discounted from the year the business closes, so the sooner it closes, the more the bill costs. Every input is an assumption of the Works.",
    });
  };
  W.rulebook = function (el) {
    // The Works' regimes (explainer/industry/works/regimes.py), ported: one steel industry, thirty years of a building
    // boom and a slump, under rules the reader sets.
    var M = { years: 30, a0: 80, boom: 0.08, boomYears: 15, slump: 0.30, after: 0.01, c: 0.6, k: 2.0, dep: 0.04,
              idleClose: 0.10, idleAt: 0.8, beta: 0.5, gamma: 0.3, labour: 1.0, wage: 0.1, share0: 0.25, k0: 95 };
    var ENTRY = ["free", "coordinated", "subsidized", "licensed"];
    var ELAB = { free: "anyone may enter", coordinated: "only the incumbents add capacity", subsidized: "local governments add plants too",
                 licensed: "licences: almost nobody adds" };
    function demand(t) { return t < M.boomYears ? M.a0 * Math.pow(1 + M.boom, t) : M.a0 * Math.pow(1 + M.boom, M.boomYears - 1) * (1 - M.slump) * Math.pow(1 + M.after, t - M.boomYears); }
    function clip(x, a, b) { return Math.max(a, Math.min(b, x)); }
    function run(v) {
      var entry = ENTRY[Math.round(v.entry)], K = M.k0, own = M.k0 * M.share0, N = null, pv = 0;
      var o = { demand: [], cap: [], price: [], jobs: [], util: [], own: [] };
      for (var t = 0; t < M.years; t++) {
        var A = demand(t), atCost = A / M.c, Q = Math.min(K, atCost), p = Math.max(M.c, A / K), util = Q / K;
        var target = M.labour * Q, hoard = 0;
        if (N === null || target >= N) N = target; else { N = N - (1 - v.fire) * (N - target); hoard = N - target; }
        var user = (v.rate + M.dep) * M.k, margin = p - M.c, signal = (margin - user * (1 - v.subsidy)) / user, inc, ent = 0;
        if (entry === "licensed") inc = signal > 0 ? M.dep + 0.02 : M.dep; else inc = clip(M.beta * signal, 0, 0.15);
        if (entry === "free") ent = clip(M.gamma * signal, 0, 0.10);
        else if (entry === "subsidized") ent = clip(M.gamma * signal, 0, 0.10) + (t < M.boomYears ? v.push : v.push / 3);
        var closing = M.dep + ((v.exit > 0.5 && util < M.idleAt) ? M.idleClose : 0);
        var share = own / K;
        var profit = share * (margin * Q - M.wage * hoard) - (v.rate + M.dep) * M.k * own + v.subsidy * M.k * inc * own;
        pv += profit / Math.pow(1 + v.rate, t + 1);
        o.demand.push(atCost); o.cap.push(K); o.price.push(p); o.jobs.push(N); o.util.push(util); o.own.push(own);
        own = own * (1 + inc - closing);
        K = Math.max(K * (1 + inc + ent - closing), own);
      }
      var b = M.boomYears, mean = function (a) { return a.reduce(function (x, y) { return x + y; }, 0) / a.length; };
      var cut = 100 * (1 - Math.min.apply(null, o.jobs.slice(b, b + 3)) / o.jobs[b - 1]);
      var over = mean(o.cap.slice(b).map(function (k, i) { return k / o.demand[b + i]; }));
      return { o: o, pv: pv, over: over, utilAfter: mean(o.util.slice(b)), priceAfter: mean(o.price.slice(b)), cut: cut,
               share: o.own[M.years - 1] / o.cap[M.years - 1] };
    }
    QB.widget(el, {
      title: "Run a steel industry under your own rule book",
      sub: "Thirty years of a building boom, then a slump. Set the cost of capital, how hard it is to lay workers off, who may add capacity, how much of a new plant the state pays for, how many plants local governments add regardless, and whether idle plants may close. The film's five rule books are in the note.",
      panels: 2, height: 300, weights: [1.3, 1],
      controls: [
        { k: "entry", label: "Who may add capacity", min: 0, max: 3, step: 1, value: 0, fmt: function (x) { return ELAB[ENTRY[Math.round(x)]]; } },
        { k: "rate", label: "Cost of capital", min: 0.02, max: 0.14, step: 0.01, value: 0.09, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "fire", label: "Share of a layoff that cannot be made within a year", min: 0, max: 0.95, step: 0.05, value: 0.1, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "subsidy", label: "Share of a new plant the state pays for", min: 0, max: 0.4, step: 0.05, value: 0, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "push", label: "Plants local governments add each boom year (subsidized entry only)", min: 0, max: 0.12, step: 0.01, value: 0.08, fmt: function (x) { return (100 * x).toFixed(0) + "% of capacity"; } },
        { k: "exit", label: "May idle plants close?", min: 0, max: 1, step: 1, value: 1, fmt: function (x) { return x > 0.5 ? "yes" : "no"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v), ts = r.o.cap.map(function (_, i) { return i; });
        var hi = Math.max(400, Math.max.apply(null, r.o.cap) * 1.1);
        var a = g[0].axes({ x: [0, M.years - 1], y: [0, hi], title: "Capacity and what buyers would take at cost", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(ts, r.o.demand, { color: "#E8EAED", width: 1.6, dash: [5, 4] });
        a.line(ts, r.o.cap, { color: "#F6C453", width: 2.4 });
        a.legend([["capacity", "#F6C453"], ["demand at cost", "#E8EAED"]], { pos: "tl" });
        var b = g[1].axes({ x: [0, M.years - 1], y: [0, 2.0], title: "Price (cost of making a unit: 0.60)", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(1); } });
        b.line(ts, r.o.price, { color: "#7EC8F5", width: 2.2 });
        b.hline(M.c, { color: "#E8554E" });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["capacity against demand at cost, after the boom", r.over.toFixed(2) + " (utilization " + (100 * r.utilAfter).toFixed(0) + "%)"],
                ["price after the boom", r.priceAfter.toFixed(2)],
                ["jobs cut in the three years after the boom", r.cut.toFixed(0) + "%"],
                ["our company: share at the end; profit after the cost of capital", (100 * r.share).toFixed(0) + "%; " + (r.pv >= 0 ? "+" : "") + r.pv.toFixed(0)]];
      },
      note: "The film's rule books: America (anyone enters, 9%, 10%, no subsidy, plants may close); Germany (anyone, 7%, 60%, none, close); Japan and Korea (incumbents only, 5%, 80%, 10%, no closing); China (local governments add plants, 4%, 40%, 25%, push 8%, no closing); India before 1991 (licences, 10%, 90%, none, no closing). Under China's rules capacity ends above what buyers would take even at cost and the price sinks to cost; under licences steel is scarce at twice its cost. Every input is an assumption of the Works.",
    });
  };
})();
