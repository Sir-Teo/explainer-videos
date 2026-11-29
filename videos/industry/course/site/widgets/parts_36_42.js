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
  // ---- Part 38: a publisher's ad load (the Works' Market and Publisher in explainer/industry/works/ads.py) -----------------
  // Each page view runs a generalized second-price auction: ads ranked by bid x quality, each winner paying the next
  // score divided by its own quality per click, never less than the reserve. Advertisers bid what a click from this viewer
  // is worth to them (with targeting) or what an average viewer is worth (without). More ad slots earn more per page but
  // drive users away; the publisher's revenue is summed over five years.
  W.adload = function (el) {
    var DRAWS = 1500, SPREAD = 0.6, MATCH = 0.8, QSD = 0.3, CTR1 = 0.04, DECAY = 0.6, VALUE = 1.0;
    var USERS0 = 10e6, PAGES = 400, GROWTH = 0.15, CHURN = 0.08, YEARS = 5, MAXN = 20;
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    var r = rng(5), Z = [];
    for (var i = 0; i < DRAWS * MAXN * 3; i++) { var u1 = Math.max(r(), 1e-12), u2 = r(); Z.push(Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2)); }
    var cache = {};
    function page(n, slots, reserve, targeted) {
      var key = [n, slots, reserve, targeted].join("|");
      if (cache[key]) return cache[key];
      var rev = 0, val = 0, empty = 0;
      for (var d = 0; d < DRAWS; d++) {
        var sc = [], q = [], tru = [];
        for (var a = 0; a < n; a++) {
          var base = d * MAXN * 3 + a * 3;
          var av = VALUE * Math.exp(SPREAD * Z[base] - SPREAD * SPREAD / 2), fit = Math.exp(MATCH * Z[base + 1] - MATCH * MATCH / 2);
          var qq = Math.exp(QSD * Z[base + 2] - QSD * QSD / 2), t = av * fit, bid = targeted ? t : av;
          sc.push(bid * qq); q.push(qq); tru.push(t);
        }
        var order = sc.map(function (x, k) { return k; }).sort(function (x, y) { return sc[y] - sc[x]; })
                      .filter(function (k) { return sc[k] >= reserve * q[k] && sc[k] > 0; });
        for (var k = 0; k < slots; k++) {
          if (k >= order.length) { empty++; continue; }
          var w = order[k], nxt = k + 1 < order.length ? sc[order[k + 1]] : 0, price = Math.max(nxt / q[w], reserve);
          var c = CTR1 * Math.pow(DECAY, k) * q[w];
          rev += c * price; val += c * tru[w];
        }
      }
      var out = { rev: rev / DRAWS, val: val / DRAWS, empty: slots ? empty / (DRAWS * slots) : 0 };
      cache[key] = out;
      return out;
    }
    function run(v, slots) {
      var p = slots > 0 ? page(v.n, slots, v.reserve, v.target > 0) : { rev: 0, val: 0, empty: 0 };
      var users = USERS0, tot = 0, us = [], rv = [];
      for (var y = 0; y < YEARS; y++) {
        us.push(users); var rr = users * PAGES * p.rev; rv.push(rr); tot += rr;
        users *= 1 + GROWTH - CHURN - v.annoy / 100 * slots;
      }
      return { users: us, rev: rv, total: tot, last: users, page: p };
    }
    QB.widget(el, {
      title: "Run an app that lives on ads",
      sub: "Your app has 10 million users who each see 400 pages a year. Each page is sold by auction among the advertisers who want it: ranked by bid x quality, each winner pays the least that would have kept its place. Choose the ad slots per page, how many advertisers compete, a reserve price per click, how much each slot annoys users, and whether advertisers can target. Five years.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "slots", label: "Ad slots per page", min: 0, max: 8, step: 1, value: 3, fmt: function (x) { return x; } },
        { k: "n", label: "Advertisers bidding for each page", min: 2, max: 20, step: 1, value: 10, fmt: function (x) { return x; } },
        { k: "reserve", label: "Reserve price per click, $", min: 0, max: 2, step: 0.1, value: 0, fmt: function (x) { return "$" + x.toFixed(2); } },
        { k: "annoy", label: "Extra users lost a year for each ad slot, %", min: 0, max: 5, step: 0.25, value: 2.5, fmt: function (x) { return x.toFixed(2) + "%"; } },
        { k: "target", label: "Targeting (1 on, 0 off)", min: 0, max: 1, step: 1, value: 1, fmt: function (x) { return x > 0 ? "on" : "off"; } },
      ],
      draw: function (g, v, s) {
        var r0 = run(v, v.slots), ys = [1, 2, 3, 4, 5];
        var top = Math.max(USERS0, Math.max.apply(null, r0.users)) / 1e6;
        var a = g[0].axes({ x: [1, 5], y: [0, top * 1.15], title: "Users (blue, millions) and revenue (gold, $100m) by year", xfmt: function (x) { return "yr " + x.toFixed(0); },
                            yfmt: function (y) { return y.toFixed(0); } });
        a.line(ys, r0.users.map(function (x) { return x / 1e6; }), { color: C.p, width: 2.4 });
        a.line(ys, r0.rev.map(function (x) { return x / 1e8; }), { color: C.spot, width: 2.4 });
        var ks = [], tot = [];
        for (var k = 0; k <= 8; k++) { ks.push(k); tot.push(run(v, k).total / 1e9); }
        var hi = Math.max.apply(null, tot);
        var b = g[1].axes({ x: [0, 8], y: [0, hi * 1.15 || 1], title: "Revenue over five years by ad slots per page, $bn", xfmt: function (x) { return x.toFixed(0); },
                            yfmt: function (y) { return y.toFixed(1); } });
        b.line(ks, tot, { color: C.gain, width: 2.4 });
        b.vline(v.slots, { color: C.p, dash: [5, 4], width: 1.4 });
        s.r = r0; s.best = ks[tot.indexOf(hi)]; s.bestv = hi;
      },
      readout: function (v, s) {
        var r = s.r, p = r.page;
        return [["revenue per 1,000 pages; slots left empty", "$" + (1000 * p.rev).toFixed(1) + "; " + (100 * p.empty).toFixed(0) + "%"],
                ["value to advertisers per 1,000 pages", "$" + (1000 * p.val).toFixed(0)],
                ["revenue over five years; users after five years", "$" + (r.total / 1e9).toFixed(2) + "bn; " + (r.last / 1e6).toFixed(1) + "m"],
                ["the best number of slots over five years", s.best + " ($" + s.bestv.toFixed(2) + "bn)"]];
      },
      note: "As in the film: with 10 advertisers, no reserve and targeting on, a thousand pages with three slots earn about $118 and the best load over five years is three or four slots, about $2.3bn; eight slots earn the most in the first year but leave about 5 million users. A reserve raises revenue only when few advertisers compete; switching targeting off cuts advertisers' value by about a quarter and the publisher's revenue by a few per cent. The runs of luck differ from the film's, so the numbers differ slightly. Every input is an assumption.",
    });
  };
  // ---- Part 39: green-light a slate (the Works' Slate in explainer/industry/works/studio.py) --------------------------------
  // Each pitch's revenue, as a multiple of its cost, is lognormal; the studio rates each pitch with a normal error on the
  // log scale and makes the ones it rates best (or picks at random). Averaged over 1,500 seeded years.
  W.greenlight = function (el) {
    var SIMS = 1500, MAXP = 60;
    function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    var r = rng(9), Z = [];
    for (var i = 0; i < SIMS * MAXP * 2; i++) { var u1 = Math.max(r(), 1e-12), u2 = r(); Z.push(Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2)); }
    function run(v, noise, random) {
      var n = Math.min(v.slate, v.pitches), ret = 0, loss = 0, losers = 0, top = [], avg = [];
      for (var k = 0; k < n; k++) avg.push(0);
      for (var s = 0; s < SIMS; s++) {
        var z = [], sig = [];
        for (var p = 0; p < v.pitches; p++) { var b = (s * MAXP + p) * 2; z.push(v.mu + v.sigma * Z[b]); sig.push(random ? Z[b + 1] : v.mu + v.sigma * Z[b] + noise * Z[b + 1]); }
        var idx = z.map(function (x, k) { return k; }).sort(function (a, b) { return sig[b] - sig[a]; }).slice(0, n);
        var m = idx.map(function (k) { return Math.exp(z[k]); }).sort(function (a, b) { return b - a; });
        var tot = m.reduce(function (a, b) { return a + b; }, 0);
        ret += tot / n - 1; if (tot < n) loss++;
        losers += m.filter(function (x) { return x < 1; }).length / n;
        top.push(m[0] / tot);
        for (k = 0; k < n; k++) avg[k] += m[k] / SIMS;
      }
      top.sort(function (a, b) { return a - b; });
      return { ret: ret / SIMS, loss: loss / SIMS, losers: losers / SIMS, top: top[Math.floor(SIMS / 2)], avg: avg };
    }
    QB.widget(el, {
      title: "Green-light a slate",
      sub: "Pitches arrive; you can afford to make some of them. Each title's revenue, as a multiple of its cost, is uncertain and skewed: most lose money and a few earn many times their cost. You rate each pitch with some error and make the ones you like best. Set the pitches, the slate, how unpredictable hits are, the median title's multiple and how good your judgment is.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "pitches", label: "Pitches a year", min: 10, max: 60, step: 5, value: 30, fmt: function (x) { return x; } },
        { k: "slate", label: "Titles you can make", min: 3, max: 20, step: 1, value: 10, fmt: function (x) { return x; } },
        { k: "sigma", label: "How unpredictable hits are (log spread)", min: 0.5, max: 1.6, step: 0.1, value: 1.1, fmt: function (x) { return x.toFixed(1); } },
        { k: "mu", label: "Log of the median title's multiple", min: -1.0, max: 0.2, step: 0.05, value: -0.6, fmt: function (x) { return x.toFixed(2) + " (" + Math.exp(x).toFixed(2) + "x)"; } },
        { k: "noise", label: "Your judgment error (log spread)", min: 0.25, max: 5, step: 0.25, value: 2, fmt: function (x) { return x.toFixed(2); } },
      ],
      draw: function (g, v, s) {
        var j = run(v, v.noise, false), rd = run(v, v.noise, true), xs = [];
        for (var k = 1; k <= j.avg.length; k++) xs.push(k);
        var top = Math.max(j.avg[0], rd.avg[0]);
        var a = g[0].axes({ x: [1, Math.max(2, xs.length)], y: [0, top * 1.1], title: "Your titles, best to worst: revenue / cost (gold: your picks; grey: random)",
                            xfmt: function (x) { return x.toFixed(0); }, yfmt: function (y) { return y.toFixed(1); } });
        a.line(xs, rd.avg, { color: C.muted, width: 2 });
        a.line(xs, j.avg, { color: C.spot, width: 2.6 });
        a.hline(1, { color: C.loss, dash: [5, 4], width: 1.2 });
        var ns = [0.25, 0.5, 1, 1.5, 2, 3, 4, 5], rs = ns.map(function (nz) { return 100 * run(v, nz, false).ret; });
        var lo = Math.min(0, Math.min.apply(null, rs)), hi = Math.max.apply(null, rs);
        var b = g[1].axes({ x: [0.25, 5], y: [lo, hi * 1.1], title: "Slate return a year by judgment error, %", xfmt: function (x) { return x.toFixed(1); },
                            yfmt: function (y) { return y.toFixed(0); } });
        b.line(ns, rs, { color: C.gain, width: 2.4 });
        b.vline(v.noise, { color: C.p, dash: [5, 4], width: 1.4 });
        s.j = j; s.rd = rd;
      },
      readout: function (v, s) {
        var j = s.j, rd = s.rd;
        return [["slate return a year: your picks; random", (100 * j.ret).toFixed(0) + "%; " + (100 * rd.ret).toFixed(0) + "%"],
                ["chance of a losing year: your picks; random", (100 * j.loss).toFixed(0) + "%; " + (100 * rd.loss).toFixed(0) + "%"],
                ["share of your titles that lose money", (100 * j.losers).toFixed(0) + "%"],
                ["the year's biggest title's share of revenue (median)", (100 * j.top).toFixed(0) + "%"]];
      },
      note: "As in the film: with 30 pitches, 10 titles, a log spread of 1.1, a median title earning 0.55x its cost and a judgment error of 2, your slate returns about 60% a year (the film's own runs give 63%) and loses money about one year in seven, against about 1% to 2% and six years in ten for a random slate; half your titles still lose money, and the biggest earns about 30% of the year's revenue. The runs of luck differ from the film's, so the numbers differ slightly. Every input is an assumption.",
    });
  };
  // ---- Part 40: launch a console (the Works' Generation in explainer/industry/works/console.py) ----------------------------
  // Players choose a console by a logit on its price and the log of its library; developers send a year's new games where a
  // game can expect the most money after the fee. Deterministic: no runs of luck.
  W.consolewar = function (el) {
    var G = { households: 100e6, consider: 0.30, cost: 500, cost_fall: 0.08, spend_lib: 0.3, b_price: 0.006, b_games: 0.9,
              outside: 1.5, dev_cost: 30e6, dev_share: 0.002, titles0: 60, life: 4, rival_fee: 0.30, years: 7 };
    function run(price, fee, v) {
      var base = [0, 0], lib = [G.titles0, G.titles0], prices = [price, v.rival], fees = [fee, G.rival_fee];
      var out = { hw: [], sw: [], share: [], titles: [], rtitles: [], hwt: 0, swt: 0 };
      for (var t = 0; t < G.years; t++) {
        var cost = G.cost * Math.pow(1 - G.cost_fall, t), left = G.households - base[0] - base[1];
        var e = [0, 1].map(function (i) { return Math.exp(G.b_games * Math.log(lib[i]) - G.b_price * prices[i]); });
        var den = e[0] + e[1] + Math.exp(G.outside);
        var buy = [0, 1].map(function (i) { return G.consider * left * e[i] / den; });
        base[0] += buy[0]; base[1] += buy[1];
        var soft = [0, 1].map(function (i) { return base[i] * v.spend * Math.pow(lib[i] / G.titles0, G.spend_lib); });
        var hw = buy[0] * (price - cost), sw = soft[0] * fee;
        out.hwt += hw; out.swt += sw;
        var net = [0, 1].map(function (i) { return G.dev_share * soft[i] * (1 - fees[i]) * G.life; });
        var pool = G.titles0 * 2 * Math.sqrt((net[0] + net[1]) / 2 / G.dev_cost);
        var w = net.map(function (x) { return Math.pow(x, v.elast); }), ws = w[0] + w[1];
        lib[0] += pool * w[0] / ws; lib[1] += pool * w[1] / ws;
        out.hw.push(hw); out.sw.push(sw); out.share.push(base[0] / Math.max(base[0] + base[1], 1));
        out.titles.push(lib[0]); out.rtitles.push(lib[1]);
      }
      out.profit = out.hwt + out.swt;
      return out;
    }
    QB.widget(el, {
      title: "Launch a console",
      sub: "You and a rival launch consoles on the same day. Players buy the console with the best mix of a low price and many games; developers make games for the console where a game earns most after your fee. Set your price, your fee on every game, the rival's price, what owners spend on games and how strongly developers follow the money, and see your profit over a seven-year generation.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "price", label: "Your console's price", min: 299, max: 699, step: 25, value: 449, fmt: function (x) { return "$" + x; } },
        { k: "fee", label: "Your fee on every game sold", min: 0, max: 0.7, step: 0.05, value: 0.3, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "rival", label: "The rival's price (its fee stays at 30%)", min: 399, max: 599, step: 25, value: 499, fmt: function (x) { return "$" + x; } },
        { k: "spend", label: "What an owner spends on games a year", min: 30, max: 150, step: 10, value: 60, fmt: function (x) { return "$" + x; } },
        { k: "elast", label: "How strongly developers follow the money", min: 1, max: 5, step: 0.5, value: 3, fmt: function (x) { return x.toFixed(1); } },
      ],
      draw: function (g, v, s) {
        var ps = [], pr = [];
        for (var p = 299; p <= 699; p += 25) { ps.push(p); pr.push(run(p, v.fee, v).profit / 1e9); }
        var bi = pr.indexOf(Math.max.apply(null, pr));
        var a = g[0].axes({ x: [299, 699], y: [Math.min(0, Math.min.apply(null, pr)), Math.max.apply(null, pr) * 1.1], title: "Your profit over the generation by your price, $bn (at your fee)",
                            xfmt: function (x) { return "$" + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        a.line(ps, pr, { color: C.gain, width: 2.4 });
        a.vline(v.price, { color: C.p, dash: [5, 4], width: 1.4 });
        var r = run(v.price, v.fee, v), ys = [1, 2, 3, 4, 5, 6, 7];
        var top = Math.max(Math.max.apply(null, r.titles), Math.max.apply(null, r.rtitles));
        var b = g[1].axes({ x: [1, 7], y: [0, top * 1.1], title: "Games on each console, year by year (gold: yours; grey: the rival's)",
                            xfmt: function (x) { return "year " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.line(ys, r.rtitles, { color: C.muted, width: 2 });
        b.line(ys, r.titles, { color: C.spot, width: 2.6 });
        s.r = r; s.best = ps[bi]; s.bestv = pr[bi];
      },
      readout: function (v, s) {
        var r = s.r;
        return [["your profit over the generation: boxes + games", "$" + (r.profit / 1e9).toFixed(2) + "bn = $" + (r.hwt / 1e9).toFixed(2) + "bn + $" + (r.swt / 1e9).toFixed(2) + "bn"],
                ["your profit on boxes in the first year", (r.hw[0] < 0 ? "-$" : "$") + Math.abs(r.hw[0] / 1e9).toFixed(2) + "bn"],
                ["your share of owners in year 7", (100 * r.share[6]).toFixed(0) + "%"],
                ["games in year 7: yours; the rival's", r.titles[6].toFixed(0) + "; " + r.rtitles[6].toFixed(0)],
                ["the best price at this fee", "$" + s.best + " ($" + s.bestv.toFixed(2) + "bn)"]];
      },
      note: "As in the film: at a 30% fee against a rival at $499, the best price is $449, below the box's $500 launch cost; you lose about $0.45bn on boxes in the first year, earn about $8.85bn over the generation ($2.44bn on boxes, $6.42bn on games) and end with 69% of owners and 520 games against the rival's 108. Raising the fee to 40% earns a little more; at 70% the developers leave for the rival. The richer the games (owners spending $150 a year), the lower the best price ($399). Move both levers and the Works finds more still: a $324 box with a 70% fee earns about $12.0bn, because cheap boxes bring the players and developers follow the players; the model leaves out the other doors real developers have (other consoles at once, personal computers, phones), which in this series' reading keep real fees near 30%. Every input is an assumption.",
    });
  };
  // ---- Part 41: share out a month of streams (the Works' Pool in explainer/industry/works/catalogue.py) --------------------
  // Pro rata: one pot split by each artist's share of all plays. User-centric: each account's money split by its own plays.
  W.streampool = function (el) {
    var ARTS = ["pop star", "jazz trio", "sleep sounds", "loop farm"];
    function groups(v) {
      var heavy = 0.2, loop = v.loop, niche = v.niche, casual = Math.max(0, 1 - heavy - niche - loop);
      return [[heavy, v.heavy, [0.8, 0, 0.2, 0]], [casual, 700, [0.85, 0.1, 0.05, 0]], [niche, 300, [0.1, 0.9, 0, 0]],
              [loop, v.loopplays, [0, 0, 0, 1]]];
    }
    function pay(v, loop) {
      var vv = { heavy: v.heavy, niche: v.niche, loop: loop, loopplays: v.loopplays, price: v.price };
      var G = groups(vv), acc = 1e6, money = acc * vv.price * 0.68, st = [0, 0, 0, 0], uc = [0, 0, 0, 0];
      G.forEach(function (g) { for (var a = 0; a < 4; a++) { st[a] += acc * g[0] * g[1] * g[2][a]; uc[a] += acc * g[0] * vv.price * 0.68 * g[2][a]; } });
      var tot = st.reduce(function (p, q) { return p + q; }, 0);
      return { pro: st.map(function (x) { return money * x / tot; }), uc: uc, per: money / tot, share: st.map(function (x) { return x / tot; }) };
    }
    QB.widget(el, {
      title: "Share out a month of streams",
      sub: "A million subscribers each pay the same price; 68% of the money goes to the owners of the music. Under pro rata, one pot is split by each artist's share of all plays; under user-centric, each subscriber's money goes only to what that subscriber played. Set how much the heavy listeners play, how many subscribers are jazz fans, and how many accounts a loop farm runs.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "heavy", label: "Plays a month by the heavy listeners (a fifth of subscribers)", min: 1000, max: 8000, step: 250, value: 4000, fmt: function (x) { return x.toLocaleString(); } },
        { k: "niche", label: "Share of subscribers who are jazz fans", min: 0.05, max: 0.5, step: 0.01, value: 0.248, fmt: function (x) { return (100 * x).toFixed(0) + "%"; } },
        { k: "loop", label: "Share of accounts run by a loop farm", min: 0, max: 0.03, step: 0.001, value: 0.002, fmt: function (x) { return (100 * x).toFixed(1) + "%"; } },
        { k: "loopplays", label: "Plays a month by each looping account", min: 10000, max: 80000, step: 5000, value: 40000, fmt: function (x) { return x.toLocaleString(); } },
        { k: "price", label: "Subscription price a month", min: 6, max: 13, step: 0.5, value: 11, fmt: function (x) { return "$" + x.toFixed(2); } },
      ],
      draw: function (g, v, s) {
        var r = pay(v, v.loop), xs = [0, 1, 2, 3];
        var top = Math.max(Math.max.apply(null, r.pro), Math.max.apply(null, r.uc)) / 1e6 * 1.15;
        var a = g[0].axes({ x: [-0.6, 3.6], y: [0, top], title: "Each artist's month, $m (green: pro rata; gold: user-centric)", xticks: xs,
                            xfmt: function (x) { return ARTS[Math.round(x)]; }, yfmt: function (y) { return y.toFixed(1); } });
        a.bars(xs.map(function (x) { return x - 0.18; }), r.pro.map(function (x) { return x / 1e6; }), 0.32, { color: C.gain });
        a.bars(xs.map(function (x) { return x + 0.18; }), r.uc.map(function (x) { return x / 1e6; }), 0.32, { color: C.spot });
        var ls = [], fp = [], fu = [];
        for (var k = 0; k <= 30; k++) { var l = k / 1000; ls.push(100 * l); var q = pay(v, l); fp.push(q.pro[3] / 1e6); fu.push(q.uc[3] / 1e6); }
        var b = g[1].axes({ x: [0, 3], y: [0, Math.max.apply(null, fp) * 1.1 + 0.01], title: "The loop farm's month by its share of accounts, $m",
                            xfmt: function (x) { return x.toFixed(1) + "%"; }, yfmt: function (y) { return y.toFixed(1); } });
        b.line(ls, fp, { color: C.gain, width: 2.4 });
        b.line(ls, fu, { color: C.spot, width: 2.4 });
        b.vline(100 * v.loop, { color: C.p, dash: [5, 4], width: 1.4 });
        s.r = r;
      },
      readout: function (v, s) {
        var r = s.r, f = function (x) { return "$" + (x / 1e6).toFixed(2) + "m"; };
        return [["a play is worth (pro rata)", (100 * r.per).toFixed(2) + " cents"],
                ["the jazz trio: pro rata; user-centric", f(r.pro[1]) + "; " + f(r.uc[1])],
                ["the pop star: pro rata; user-centric", f(r.pro[0]) + "; " + f(r.uc[0])],
                ["the loop farm: pro rata; user-centric", f(r.pro[3]) + "; " + f(r.uc[3])],
                ["the loop farm's share of plays", (100 * r.share[3]).toFixed(1) + "%"]];
      },
      note: "As in the film: with these settings a play is worth 0.56 cents; the jazz trio gets $0.59m under pro rata and $2.08m under user-centric, the pop star $5.44m and $4.88m, the sleep sounds $1.00m and $0.50m, and the loop farm, with 0.2% of accounts and 6% of plays, $0.45m and $0.01m. At 2% of accounts the farm takes $2.92m under pro rata. Every input is an assumption.",
    });
  };
  // ---- Part 42: price a model (the Works' Model in explainer/industry/works/lab.py) ---------------------------------------
  // Customers choose between your model and a cheaper rival by a logit on your lead in quality and the log of each price;
  // the lead above a floor halves every few months; the training bill is spent before the first token is sold.
  W.modelprice = function (el) {
    var M = { lead: 3.5, floor: 1.0, tokens0: 400e12, growth: 0.05, elasticity: 1.5, months: 18, people: 60e6 };
    function run(price, v) {
      var cum = -v.train * 1e9, payback = null, share = [], cums = [], rev = 0, srv = 0;
      for (var t = 0; t < M.months; t++) {
        var lead = M.floor + (M.lead - M.floor) * Math.pow(0.5, t / v.half);
        var u = lead - M.elasticity * Math.log(price), ur = -M.elasticity * Math.log(v.rival);
        var sh = Math.exp(u) / (Math.exp(u) + Math.exp(ur));
        var tok = M.tokens0 * Math.pow(1 + M.growth, t) * sh;
        var r = tok / 1e6 * price, c = tok / 1e6 * v.serve;
        rev += r; srv += c;
        cum += r - c - M.people;
        if (payback === null && cum >= 0) payback = t + 1;
        share.push(sh); cums.push(cum);
      }
      return { profit: cum, payback: payback, share: share, cum: cums, gm: 1 - srv / rev };
    }
    var PR = [1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40];
    QB.widget(el, {
      title: "Price a model",
      sub: "You have spent billions training a model and must set the price of a million tokens. Customers choose between your model and a rival's cheaper one; your lead in quality shrinks month by month as rivals catch up. Set your price, the rival's price, how fast the lead fades, what training cost and what a million tokens costs to serve, and see your profit over eighteen months.",
      panels: 2, height: 300, weights: [1, 1],
      controls: [
        { k: "price", label: "Your price per million tokens", min: 1, max: 40, step: 0.5, value: 8, fmt: function (x) { return "$" + x.toFixed(2); } },
        { k: "rival", label: "The rival's price per million tokens", min: 0.1, max: 2, step: 0.05, value: 0.5, fmt: function (x) { return "$" + x.toFixed(2); } },
        { k: "half", label: "Months for your lead to halve", min: 2, max: 18, step: 1, value: 6, fmt: function (x) { return x + " months"; } },
        { k: "train", label: "Cost to train the model", min: 1, max: 20, step: 0.5, value: 5, fmt: function (x) { return "$" + x.toFixed(1) + "bn"; } },
        { k: "serve", label: "Cost to serve a million tokens", min: 0.3, max: 4, step: 0.1, value: 1.5, fmt: function (x) { return "$" + x.toFixed(2); } },
      ],
      draw: function (g, v, s) {
        var lx = PR.map(function (p) { return Math.log10(p); }), pr = PR.map(function (p) { return run(p, v).profit / 1e9; });
        var bi = pr.indexOf(Math.max.apply(null, pr));
        var a = g[0].axes({ x: [0, Math.log10(40)], y: [Math.min.apply(null, pr) * 1.05, Math.max(0.5, Math.max.apply(null, pr) * 1.15)],
                            title: "Profit over 18 months by your price, $bn (price on a log scale)",
                            xticks: [0, Math.log10(2), Math.log10(5), 1, Math.log10(20), Math.log10(40)],
                            xfmt: function (x) { return "$" + Math.round(Math.pow(10, x)); }, yfmt: function (y) { return y.toFixed(0); } });
        a.hline(0, { color: C.muted });
        a.line(lx, pr, { color: C.gain, width: 2.4 });
        a.vline(Math.log10(v.price), { color: C.p, dash: [5, 4], width: 1.4 });
        var r = run(v.price, v), ms = [];
        for (var k = 1; k <= M.months; k++) ms.push(k);
        var sh = r.share.map(function (x) { return 100 * x; }), cm = r.cum.map(function (x) { return x / 1e8; });
        var lo = Math.min(0, Math.min.apply(null, cm)), hi = Math.max(100 * r.share[0], Math.max.apply(null, cm));
        var b = g[1].axes({ x: [1, M.months], y: [lo * 1.05, hi * 1.1], title: "Your share of tokens, % (purple) and money back so far, $100m (green)",
                            xfmt: function (x) { return "month " + x.toFixed(0); }, yfmt: function (y) { return y.toFixed(0); } });
        b.hline(0, { color: C.muted });
        b.line(ms, sh, { color: C.p, width: 2.2 });
        b.line(ms, cm, { color: C.gain, width: 2.4 });
        s.r = r; s.best = PR[bi]; s.bestv = pr[bi];
      },
      readout: function (v, s) {
        var r = s.r;
        return [["profit over 18 months", (r.profit < 0 ? "-$" : "$") + Math.abs(r.profit / 1e9).toFixed(2) + "bn"],
                ["pays back the training in", r.payback ? "month " + r.payback : "never, within 18 months"],
                ["gross margin over serving costs", (100 * r.gm).toFixed(0) + "%"],
                ["your share of tokens: first month; last", (100 * r.share[0]).toFixed(0) + "%; " + (100 * r.share[r.share.length - 1]).toFixed(0) + "%"],
                ["the best price on this grid", "$" + s.best + " (" + (s.bestv < 0 ? "-$" : "$") + Math.abs(s.bestv).toFixed(2) + "bn)"]];
      },
      note: "As in the film: with training at $5bn, serving at $1.50 a million tokens, a rival at $0.50 and a lead that halves every six months, the best price is $8, earning about $2.26bn over eighteen months with an 81% gross margin and paying back in month 10; cost plus 20% ($1.80) loses about $4.4bn. If the lead halves every three months the model never pays back; every twelve months, it makes about $6.1bn. A rival at $0.10 leaves a loss at any price. Every input is an assumption.",
    });
  };
})();
