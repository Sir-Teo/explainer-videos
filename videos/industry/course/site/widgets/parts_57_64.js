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
      note: "The film's rule books: America (anyone enters, 9%, 10%, no subsidy, plants may close); Germany (anyone, 7%, 60%, none, close); Japan and Korea (incumbents only, 5%, 80%, 10%, no closing); China (local governments add plants, 4%, 40%, 25%, push 8%, no closing); India before 1991 (licences, 10%, 90%, none, no closing). Under China's rules capacity overshoots what buyers would take even at cost for years and the price sinks to cost; under licences steel is scarce at twice its cost. Every input is an assumption of the Works.",
    });
  };
  W.quarter = function (el) {
    // The Works' analyst (explainer/industry/works/analyst.py), ported: The Home Depot's quarterly net sales ($bn, from its
    // Forms 10-Q and 10-K) and the Census Bureau's sales at building-material and garden stores over the same three months
    // ($bn, FRED MRTSSM444USN, not seasonally adjusted); each row is [quarter end, weeks, sales, stores' sales].
    var Q = [["2012-01-29", 13, 16.014, 61.057], ["2012-04-29", 13, 17.808, 68.119],
             ["2012-07-29", 13, 20.570, 78.451], ["2012-10-28", 13, 18.130, 70.512],
             ["2013-02-03", 14, 18.246, 63.311], ["2013-05-05", 13, 19.124, 69.904],
             ["2013-08-04", 13, 22.522, 87.008], ["2013-11-03", 13, 19.470, 75.676],
             ["2014-02-02", 13, 17.696, 65.169], ["2014-05-04", 13, 19.687, 72.495],
             ["2014-08-03", 13, 23.811, 91.433], ["2014-11-02", 13, 20.516, 79.341],
             ["2015-02-01", 13, 19.162, 69.071], ["2015-05-03", 13, 20.891, 75.607],
             ["2015-08-02", 13, 24.829, 92.528], ["2015-11-01", 13, 21.819, 81.131],
             ["2016-01-31", 13, 20.980, 73.253], ["2016-05-01", 13, 22.762, 82.586],
             ["2016-07-31", 13, 26.472, 95.256], ["2016-10-30", 13, 23.154, 83.540],
             ["2017-01-29", 13, 22.207, 75.110], ["2017-04-30", 13, 23.887, 82.371],
             ["2017-07-30", 13, 28.108, 98.424], ["2017-10-29", 13, 25.026, 88.357],
             ["2018-01-28", 13, 23.883, 79.025], ["2018-04-29", 13, 24.947, 85.267],
             ["2018-07-29", 13, 30.463, 106.512], ["2018-10-28", 13, 26.302, 94.480],
             ["2019-02-03", 14, 26.491, 84.755], ["2019-05-05", 13, 26.381, 88.884],
             ["2019-08-04", 13, 30.839, 105.716], ["2019-11-03", 13, 27.223, 95.938],
             ["2020-02-02", 13, 25.782, 85.937], ["2020-05-03", 13, 28.260, 94.739],
             ["2020-08-02", 13, 38.053, 124.799], ["2020-11-01", 13, 33.536, 112.126],
             ["2021-01-31", 13, 32.261, 101.621], ["2021-05-02", 13, 37.500, 122.000],
             ["2021-08-01", 13, 41.118, 136.758], ["2021-10-31", 13, 36.820, 121.980],
             ["2022-01-30", 13, 35.719, 115.502], ["2022-05-01", 13, 38.908, 127.953],
             ["2022-07-31", 13, 43.792, 146.595], ["2022-10-30", 13, 38.872, 135.454],
             ["2023-01-29", 13, 35.831, 118.938], ["2023-04-30", 13, 37.257, 123.781],
             ["2023-07-30", 13, 42.916, 145.002], ["2023-10-29", 13, 37.710, 131.361],
             ["2024-01-28", 13, 34.786, 114.219], ["2024-04-28", 13, 36.418, 122.619],
             ["2024-07-28", 13, 43.175, 142.403], ["2024-10-27", 13, 40.217, 133.660],
             ["2025-02-02", 14, 39.704, 115.103], ["2025-05-04", 13, 39.856, 121.882],
             ["2025-08-03", 13, 45.277, 140.549], ["2025-11-02", 13, 41.352, 128.631],
             ["2026-02-01", 13, 38.198, 115.171], ["2026-05-03", 13, 41.765, 127.073],
             ["2026-08-02", 13, 47.861, 147.386], ["2026-11-01", 13, 43.398, null]];
    var HOW = ["the filings alone", "the data alone", "the data and the filings"];
    function wk(q, weeks) { return weeks ? q[1] : 13; }
    function ratio(q, weeks) { return q[2] / q[3] * 13 / wk(q, weeks); }
    function forecast(i, how, weeks) {
      var q = Q[i], w = wk(q, weeks);
      if (how === 0) {
        var last = Q[i - 1], lastLy = Q[i - 5], ly = Q[i - 4];
        var g = (last[2] / wk(last, weeks)) / (lastLy[2] / wk(lastLy, weeks));
        return ly[2] / wk(ly, weeks) * g * w;
      }
      var r = ratio(Q[i - 4], weeks);
      if (how === 2) r *= ratio(Q[i - 1], weeks) / ratio(Q[i - 5], weeks);
      return r * q[3] * w / 13;
    }
    function quantile(s, p) {
      var x = p * (s.length - 1), i = Math.floor(x), j = Math.min(i + 1, s.length - 1);
      return s[i] + (s[j] - s[i]) * (x - i);
    }
    function band(errs, level) {
      var s = errs.slice().sort(function (a, b) { return a - b; });
      return [quantile(s, (1 - level) / 2), quantile(s, 1 - (1 - level) / 2)];
    }
    function yf(end) { return +end.slice(0, 4) + (+end.slice(5, 7) - 1) / 12 + (+end.slice(8, 10)) / 365; }
    function run(v) {
      var how = Math.round(v.how), weeks = v.weeks > 0.5, out = [];
      for (var i = 5; i < Q.length; i++) {
        if (Q[i][0] < "2015-01-01" || Q[i][3] === null) continue;
        var f = forecast(i, how, weeks);
        out.push({ end: Q[i][0], x: yf(Q[i][0]), actual: Q[i][2], forecast: f, error: 100 * (f / Q[i][2] - 1) });
      }
      var e = out.map(function (r) { return r.error; });
      var mae = e.reduce(function (a, b) { return a + Math.abs(b); }, 0) / e.length;
      var bias = e.reduce(function (a, b) { return a + b; }, 0) / e.length;
      var worst = out.reduce(function (a, b) { return Math.abs(b.error) > Math.abs(a.error) ? b : a; });
      var win = Math.round(v.window), lvl = v.level, hit = 0, n = 0, lo = [], hi = [], xs = [];
      for (var k = win; k < out.length; k++) {
        var b = band(e.slice(k - win, k), lvl), r = out[k];
        lo.push(b[0]); hi.push(b[1]); xs.push(r.x);
        if (r.forecast / (1 + b[1] / 100) <= r.actual && r.actual <= r.forecast / (1 + b[0] / 100)) hit++;
        n++;
      }
      return { out: out, mae: mae, bias: bias, worst: worst, coverage: n ? hit / n : NaN, lo: lo, hi: hi, bx: xs, how: how };
    }
    QB.widget(el, {
      title: "Forecast The Home Depot's quarter, and score yourself",
      sub: "Each quarter since 2015 is forecast using only what was public before the company reported. Choose what the forecaster reads, whether it counts the weeks in each quarter from the company's fiscal calendar, and how its range is built from its own past misses. Then see how often the range held.",
      panels: 2, height: 300, weights: [1.2, 1],
      controls: [
        { k: "how", label: "What the forecaster reads", min: 0, max: 2, step: 1, value: 2, fmt: function (x) { return HOW[Math.round(x)]; } },
        { k: "weeks", label: "Count the weeks from the 10-K (a 53-week year's last quarter has 14)", min: 0, max: 1, step: 1, value: 1, fmt: function (x) { return x > 0.5 ? "yes" : "no: every quarter 13 weeks"; } },
        { k: "level", label: "The range should hold this share of the time", min: 0.5, max: 0.95, step: 0.05, value: 0.8, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "window", label: "Past misses used to build each range", min: 8, max: 30, step: 1, value: 20, fmt: function (x) { return Math.round(x) + " quarters"; } },
      ],
      draw: function (g, v, s) {
        var r = run(v), xs = r.out.map(function (o) { return o.x; });
        var a = g[0].axes({ x: [2015, 2027], y: [15, 50], title: "Net sales each quarter, $bn", xlabel: "fiscal quarter ended",
                            yfmt: function (y) { return y.toFixed(0); }, xfmt: function (x) { return x.toFixed(0); } });
        a.line(xs, r.out.map(function (o) { return o.actual; }), { color: "#E8EAED", width: 2.2 });
        a.line(xs, r.out.map(function (o) { return o.forecast; }), { color: "#F6C453", width: 1.8, dash: [5, 4] });
        a.legend([["reported", "#E8EAED"], ["forecast: " + HOW[r.how], "#F6C453"]], { pos: "tl" });
        var b = g[1].axes({ x: [2015, 2027], y: [-15, 25], title: "Forecast less reported, %, with the range", xlabel: "fiscal quarter ended",
                            yfmt: function (y) { return (y > 0 ? "+" : "") + y.toFixed(0) + "%"; }, xfmt: function (x) { return x.toFixed(0); } });
        b.hline(0, { color: "#9AA3B2" });
        b.line(r.bx, r.lo, { color: "#7BD88F", width: 1.4, dash: [4, 3] });
        b.line(r.bx, r.hi, { color: "#7BD88F", width: 1.4, dash: [4, 3] });
        b.dots(xs, r.out.map(function (o) { return o.error; }), { color: "#F6C453", r: 3 });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["average miss, " + r.out.length + " quarters", r.mae.toFixed(1) + "%"],
                ["bias (average error)", (r.bias >= 0 ? "+" : "") + r.bias.toFixed(1) + "%"],
                ["worst quarter", (r.worst.error >= 0 ? "+" : "") + r.worst.error.toFixed(1) + "% (ended " + r.worst.end + ")"],
                ["how often the " + (100 * v.level).toFixed(0) + "% range held", isNaN(r.coverage) ? "n/a" : (100 * r.coverage).toFixed(0) + "%"]];
      },
      note: "The film's forecasters: the filings alone (average miss 2.9%), the data alone (2.7%, too low after each acquisition) and both (1.9%). Turn the week count off and the 14-week quarters of fiscal 2018 and 2024, and the quarters after them, go wrong. The ranges come from each forecaster's own earlier misses; built from 20 quarters at 80%, they held about two times in three. The Census figures are today's revised ones, not those available at the time.",
    });
  };
  W.dataroom = function (el) {
    // The Works' diligence (explainer/industry/works/diligence.py), ported: an invented dental-software company whose
    // truth is known, bought with debt; the reader sets the price, the debt and the next five years.
    var T = { years: [2021, 2022, 2023, 2024, 2025], legacy: 6000, newOffices: [1200, 1300, 1400, 1500, 1600], arpa: 6.0,
              priceUp: 0.04, firstRetain: [0.92, 0.885, 0.85, 0.815, 0.78], laterRetain: 0.95, dso: [4, 7, 10, 14, 20],
              dsoEnd: 2026, dsoMargin: 0.70, grossMargin: 0.70, cac: 9.0, rdRatio: 0.18, rdCap: 0.6, gaRatio: 0.08,
              oneOffs: [2.0, 2.4, 2.2, 2.6, 2.8], days: [45, 50, 58, 66, 74] };
    var RATE = 0.09, EXIT = 14, COV = 7.0, TAX = 0.25, N = 5;
    function alive(c, age, r1) { if (age < 0) return 0; if (age === 0) return 1; return (r1 === undefined ? T.firstRetain[c] : r1) * Math.pow(T.laterRetain, age - 1); }
    function book() {
      var k = N - 1, office = 0;
      for (var c = 0; c < N; c++) office += T.newOffices[c] * alive(c, k - c) * T.arpa * Math.pow(1 + T.priceUp, k - c) / 1000;
      var legacy = T.legacy * Math.pow(T.laterRetain, k), legacyRev = legacy * T.arpa * Math.pow(1 + T.priceUp, k + 1) / 1000;
      var revenue = office + legacyRev + T.dso[k];
      var reported = revenue - (1 - T.grossMargin) * revenue - T.cac * T.newOffices[k] / 1000 - (1 - T.rdCap) * T.rdRatio * revenue
                     - T.gaRatio * revenue - T.oneOffs[k];
      return { revenue: revenue, office: office + legacyRev, legacy: legacy, adjusted: reported + T.oneOffs[k],
               cash: reported - T.rdCap * T.rdRatio * revenue, receivables: revenue * T.days[k] / 365 };
    }
    function project(cs) {
      var b = book(), mOffice = (b.adjusted - T.dsoMargin * T.dso[N - 1]) / b.office, rows = [], rec = b.receivables;
      for (var k = 1; k <= 5; k++) {
        var old = b.legacy * Math.pow(T.laterRetain, k) * T.arpa * Math.pow(1 + T.priceUp, N) * Math.pow(1 + cs.priceUp, k) / 1000;
        for (var c = 0; c < N; c++) old += T.newOffices[c] * alive(c, N - 1 - c + k) * T.arpa * Math.pow(1 + T.priceUp, N - 1 - c) * Math.pow(1 + cs.priceUp, k) / 1000;
        var nw = 0;
        for (var j = 1; j <= k; j++) nw += cs.newOffices * alive(0, k - j, cs.firstRetain) * T.arpa * Math.pow(1 + cs.priceUp, k - 1) / 1000;
        var year = T.years[N - 1] + k, grown = T.dso[N - 1] * Math.pow(1 + cs.dsoGrowth, k);
        var dso = (year <= T.dsoEnd || cs.dsoAfter === null) ? grown : cs.dsoAfter;
        var revenue = old + nw + dso, adj = mOffice * (old + nw) + T.dsoMargin * dso, cap = T.rdRatio * T.rdCap * revenue;
        var receivables = revenue * cs.days / 365;
        rows.push({ year: year, revenue: revenue, adjusted: adj, cash: adj - T.oneOffs[N - 1] - cap, dRec: receivables - rec });
        rec = receivables;
      }
      return rows;
    }
    function irr(flows) {
      function npv(r) { return flows.reduce(function (a, f, i) { return a + f / Math.pow(1 + r, i); }, 0); }
      var lo = -0.99, hi = 5.0;
      if (npv(lo) * npv(hi) > 0) return NaN;
      for (var i = 0; i < 200; i++) { var mid = (lo + hi) / 2; if (npv(lo) * npv(mid) <= 0) hi = mid; else lo = mid; }
      return (lo + hi) / 2;
    }
    function lbo(cs, price, leverage) {
      var b = book(), debt0 = Math.min(leverage * b.adjusted, 0.9 * price), debt = debt0, equity = price - debt0;
      var rows = project(cs), worst = 0;
      rows.forEach(function (r) {
        var interest = RATE * debt, taxes = Math.max(0, TAX * (r.cash - interest)), free = r.cash - r.dRec - interest - taxes;
        debt = Math.max(0, debt - free); r.debt = debt; r.lev = r.adjusted > 0 ? debt / r.adjusted : Infinity;
        worst = Math.max(worst, r.lev);
      });
      var proceeds = Math.max(0, EXIT * rows[4].adjusted - debt);
      var flows = [-equity, 0, 0, 0, 0, proceeds];
      return { rows: rows, debt0: debt0, equity: equity, worst: worst, breach: worst > COV, irr: proceeds > 0 ? irr(flows) : -1,
               multiple: proceeds / equity, opening: debt0 / b.adjusted, adjusted: b.adjusted, cash0: b.cash };
    }
    var DSO = ["renews and grows 15% a year", "renews, flat", "leaves when its contract ends"];
    QB.widget(el, {
      title: "Run the data room: price the deal, then survive the downside",
      sub: "An invented company sells software to dental offices; its truth is known. The seller asks 16 times its adjusted EBITDA of $37.1m. Choose the price, how much to borrow (in times adjusted EBITDA), what happens to the largest customer, how many offices are won each year and how long new ones stay. Then see the equity's return and whether the loan's 7.0x limit holds.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "price", label: "Price paid", min: 250, max: 700, step: 10, value: 590, fmt: function (x) { return "$" + x.toFixed(0) + "m"; } },
        { k: "lev", label: "Debt, times adjusted EBITDA", min: 2, max: 7, step: 0.5, value: 6, fmt: function (x) { return x.toFixed(1) + "x"; } },
        { k: "dso", label: "The largest customer (21% of revenue)", min: 0, max: 2, step: 1, value: 1, fmt: function (x) { return DSO[Math.round(x)]; } },
        { k: "won", label: "Offices won each year", min: 1000, max: 2200, step: 100, value: 1600, fmt: function (x) { return x.toFixed(0); } },
        { k: "keep", label: "New offices still customers after a year", min: 0.70, max: 0.92, step: 0.01, value: 0.78, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
      ],
      draw: function (g, v, s) {
        var d = Math.round(v.dso);
        var cs = { newOffices: v.won, firstRetain: v.keep, priceUp: 0.03, dsoAfter: d === 2 ? 0 : null,
                   dsoGrowth: d === 0 ? 0.15 : 0, days: 74 };
        var r = lbo(cs, v.price, v.lev), ys = [2025].concat(r.rows.map(function (x) { return x.year; }));
        var a = g[0].axes({ x: [2025, 2030], y: [0, 90], title: "Adjusted EBITDA, $m", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0); }, xfmt: function (x) { return x.toFixed(0); } });
        a.line(ys, [r.adjusted].concat(r.rows.map(function (x) { return x.adjusted; })), { color: "#F6C453", width: 2.4 });
        a.line(ys, [r.cash0].concat(r.rows.map(function (x) { return x.cash; })), { color: "#7EC8F5", width: 2.0, dash: [5, 4] });
        a.legend([["adjusted EBITDA", "#F6C453"], ["cash EBITDA", "#7EC8F5"]], { pos: "tl" });
        var b = g[1].axes({ x: [2025, 2030], y: [0, 12], title: "Debt / adjusted EBITDA, against the loan's limit", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0) + "x"; }, xfmt: function (x) { return x.toFixed(0); } });
        b.line(ys, [r.opening].concat(r.rows.map(function (x) { return Math.min(12, x.lev); })), { color: r.breach ? "#E8554E" : "#7BD88F", width: 2.4 });
        b.hline(COV, { color: "#E8EAED" });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r;
        return [["borrowed / the fund's own money", "$" + r.debt0.toFixed(0) + "m / $" + r.equity.toFixed(0) + "m"],
                ["the equity's return a year (5 years, sold at 14x)", isNaN(r.irr) ? "n/a" : (r.irr >= 0 ? "+" : "") + (100 * r.irr).toFixed(1) + "%"],
                ["money back, as a multiple of the equity", r.multiple.toFixed(2) + "x"],
                ["worst debt / EBITDA; the 7.0x limit", r.worst.toFixed(1) + "x; " + (r.breach ? "broken" : "held")]];
      },
      note: "The film's cases: the seller's (1,700 offices a year growing 8%, 88% retention, the customer renewing and growing) earns about 16% at the $593m asked; the diligence base case (1,600 offices, 78%, the customer flat) about 5%; the downside (1,400 offices, 74%, the customer leaving) loses money and breaks the limit. The memo bids $400m with 5.0x of debt. Every input is an assumption of the Works, about an invented company.",
    });
  };

  W.report = function (el) {
    // The Works' report (explainer/industry/works/report.py), ported: Part 64's model funeral home, and the race between
    // deaths and a rising share of cremations. Deaths grow evenly from the Census Bureau's estimate for 2024 (3.087m, the
    // year to June) to its 2023 projection for 2040 (3.725m), about 1.2% a year, as in the film.
    var D0 = 3.087, D40 = 3.725, DEATHS = [];
    for (var i = 0; i <= 16; i++) DEATHS.push(D0 * Math.pow(D40 / D0, i / 16));
    var STAFF = 6, WAGE = 62, MERCH = 0.22;
    function home(calls, crem, pb, pc, fixed) {
      var revenue = calls * ((1 - crem) * pb + crem * pc), merch = MERCH * revenue, labour = STAFF * WAGE;
      var profit = revenue - merch - labour - fixed, perCall = revenue / calls;
      return { revenue: revenue, perCall: perCall, profit: profit, margin: profit / revenue,
               breakEven: (labour + fixed) / (perCall * (1 - MERCH)) };
    }
    QB.widget(el, {
      title: "Run a funeral home, then run the race to 2040",
      sub: "A model funeral home from Part 64: six staff at about $62k each with benefits, merchandise bought at 22% of revenue. Set how many funerals it handles, the share that are cremations, what a burial and a cremation bring in, and the cost of the building and vehicles. Then set how fast cremation rises and see whether the Census Bureau's projected deaths outrun it.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "calls", label: "Funerals a year", min: 100, max: 400, step: 5, value: 235, fmt: function (x) { return x.toFixed(0); } },
        { k: "crem", label: "Share that are cremations", min: 0.4, max: 0.9, step: 0.01, value: 0.64, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "pb", label: "Revenue from a burial", min: 6.5, max: 11, step: 0.1, value: 9.0, fmt: function (x) { return "$" + x.toFixed(1) + "k"; } },
        { k: "pc", label: "Revenue from a cremation", min: 2.5, max: 5, step: 0.1, value: 3.8, fmt: function (x) { return "$" + x.toFixed(1) + "k"; } },
        { k: "fixed", label: "Building, vehicles, upkeep a year", min: 250, max: 450, step: 10, value: 330, fmt: function (x) { return "$" + x.toFixed(0) + "k"; } },
        { k: "pace", label: "Cremation share's rise a year (the race)", min: 0, max: 2, step: 0.1, value: 0.5, fmt: function (x) { return "+" + x.toFixed(1) + " points"; } },
      ],
      draw: function (g, v, s) {
        var xs = [], ys = [];
        for (var c = 100; c <= 400; c += 10) { xs.push(c); ys.push(home(c, v.crem, v.pb, v.pc, v.fixed).profit / 1000); }
        var h = home(v.calls, v.crem, v.pb, v.pc, v.fixed);
        var a = g[0].axes({ x: [100, 400], y: [-0.6, 1.2], title: "Profit before head office, $m a year", xlabel: "funerals a year",
                            yfmt: function (y) { return y.toFixed(1); }, xfmt: function (x) { return x.toFixed(0); } });
        a.line(xs, ys, { color: "#7BD88F", width: 2.4 });
        a.hline(0, { color: "#E8EAED" });
        a.dots([v.calls], [h.profit / 1000], { color: "#F6C453", r: 5 });
        if (h.breakEven >= 100 && h.breakEven <= 400) a.vline(h.breakEven, { color: "#E8554E" });
        var yrs = [], dIdx = [], rIdx = [], p0 = home(v.calls, v.crem, v.pb, v.pc, v.fixed).perCall;
        for (var k = 0; k < DEATHS.length; k++) {
          var sh = Math.min(0.99, v.crem + v.pace * k / 100), p = (1 - sh) * v.pb + sh * v.pc;
          yrs.push(2024 + k); dIdx.push(100 * DEATHS[k] / DEATHS[0]); rIdx.push(100 * DEATHS[k] * p / (DEATHS[0] * p0));
        }
        var b = g[1].axes({ x: [2024, 2040], y: [70, 140], title: "Index, 2024 = 100: deaths and the industry's revenue", xlabel: "year",
                            yfmt: function (y) { return y.toFixed(0); }, xfmt: function (x) { return x.toFixed(0); } });
        b.line(yrs, dIdx, { color: "#9AA3B2", width: 2.0 });
        b.line(yrs, rIdx, { color: rIdx[rIdx.length - 1] >= 100 ? "#F6C453" : "#E8554E", width: 2.4 });
        b.hline(100, { color: "#E8EAED" });
        b.legend([["deaths (Census estimate to 2023 projection)", "#9AA3B2"], ["revenue at today's prices", "#F6C453"]], { pos: "tl" });
        s.h = h; s.end = rIdx[rIdx.length - 1]; s.dEnd = dIdx[dIdx.length - 1];
        s.cagr = 100 * (Math.pow(s.end / 100, 1 / 16) - 1);
      },
      readout: function (v, s) {
        var h = s.h;
        return [["revenue; per funeral", "$" + (h.revenue / 1000).toFixed(2) + "m; $" + (1000 * h.perCall).toFixed(0)],
                ["profit before head office (margin)", (h.profit < 0 ? "-$" : "$") + Math.abs(h.profit / 1000).toFixed(2) + "m (" + (100 * h.margin).toFixed(0) + "%)"],
                ["break-even", h.breakEven.toFixed(0) + " funerals a year"],
                ["2040: deaths; revenue at today's prices", s.dEnd.toFixed(0) + "; " + s.end.toFixed(0) + " (" + (s.cagr >= 0 ? "+" : "") + s.cagr.toFixed(1) + "% a year)"]];
      },
      note: "The film's model: 234 funerals, 64.4% cremations (SCI's 2025 rates), $9.0k a burial and $3.8k a cremation, $330k of fixed costs: revenue $1.32m, 25% kept before head office, break-even at 159 funerals; each point of cremation share takes about $52 a funeral. Deaths grow from the Census Bureau's 2024 estimate to its 2023 projection for 2040; prices, staff and costs are this series' assumptions.",
    });
  };
})();
