
  // ---------------------------------------------------------------- Christmas tree: stands where the plant is (1 to 26 December); tap it to decorate it
  // Drag ornaments from the velvet tray onto the glowing hooks, the star goes on top; Gaston helps when tapped; the switch turns the fairy lights on and off.
  // New ornaments come from the Advent calendar doors.
  var XT = /*XTREE*/;
  var xtI = {}; function xtImg(k, src) { if (!xtI[k]) { xtI[k] = new Image(); xtI[k].src = src; } return xtI[k]; }
  ["bg", "tree", "tray", "switch", "presents", "ham", "ham_up", "ham_wow", "star", "rtree"].forEach(function (k) { xtImg(k, XT[k]); });
  Object.keys(XT.orn).forEach(function (k) { xtImg("o_" + k, XT.orn[k]); });
  XT.halo.forEach(function (src, i) { xtImg("h" + i, src); });
  var XT_KINDS = ["star", "red", "gold", "blue", "silver", "green", "pink", "straw", "cone", "bell", "ginger", "bird", "candle", "lantern"];
  var XT_GIFT = ["red", "gold", "blue", "silver", "green", "pink", "straw", "straw", "cone", "bell", "ginger", "bird", "candle", "candle", "lantern"];
  function xtOk(k) { var im = xtI[k]; return im && im.complete && im.naturalWidth > 0; }
  function xtSeason() { var f = festival(); return f === "advent" || f === "weihnachten"; }
  function xtState() {
    var y = new Date().getFullYear();
    if (!garden.xtree || garden.xtree.year !== y) garden.xtree = { year: y, hooks: {}, star: false, lights: true, own: { star: 1, red: 3, gold: 3, blue: 2, straw: 2, candle: 2 }, done: false };
    var X = garden.xtree;
    if (!X.more) {   // one more of every kind and ten candles to start with (also for trees that already exist)
      XT_KINDS.forEach(function (k) { if (k !== "star") X.own[k] = (X.own[k] || 0) + 1; });
      X.own.candle = Math.max(X.own.candle, 10); X.more = true;
    }
    return X;
  }
  function xtFree(k) { var X = xtState(), used = 0; Object.keys(X.hooks).forEach(function (i) { if (X.hooks[i] === k) used++; }); if (k === "star") used = X.star ? 1 : 0; return (X.own[k] || 0) - used; }
  function xtTrayKinds() { return XT_KINDS.filter(function (k) { return (xtState().own[k] || 0) > 0; }); }
  // a new ornament from an Advent door
  function xtGift() {
    var X = xtState(), k = XT_GIFT[Math.floor(Math.random() * XT_GIFT.length)];
    X.own[k] = (X.own[k] || 0) + 1; xtRoomDraw(); return XT.names[k];
  }
  // ---------------- close-up
  var xtEl = null, xtCv, xtC, xtCap, xtRaf = 0, xtDrag = null, xtPage = 0, xtSway = {}, xtHamT = 0, xtCapT = 0, xtSnow = [];
  for (var xi = 0; xi < 40; xi++) xtSnow.push({ x: Math.random(), y: Math.random(), v: .002 + Math.random() * .003, d: Math.random() * 6 });
  function xtMsg(t) { if (!xtCap) return; xtCap.textContent = t; xtCap.hidden = !t; clearTimeout(xtCapT); if (t) xtCapT = setTimeout(function () { xtCap.hidden = true; }, 2800); }
  function xtTxt(s, x, y, col) { xtC.fillStyle = col; for (var i = 0; i < s.length; i++) { var gl = PF[s[i]]; if (!gl) { x += 4; continue; } var rows = gl.split(","); rows.forEach(function (r, yy) { for (var xx = 0; xx < r.length; xx++) if (r[xx] === "1") xtC.fillRect(x + xx, y + yy, 1, 1); }); x += rows[0].length + 1; } }
  function xtOrn(k, x, y, now, sway) {     // (x, y) = the hook; the sprite hangs from its thread
    if (k === "star") { if (xtOk("star")) xtC.drawImage(xtI.star, x - 8, y - 8); return; }
    if (!xtOk("o_" + k)) return;
    var dx = sway ? Math.round(Math.sin((now - sway) / 90) * 1.6 * Math.exp(-(now - sway) / 700)) : 0;
    xtC.drawImage(xtI["o_" + k], x - 6 + dx, y - 3);
    if (k === "candle") { var f = Math.floor(now / 140) % 3; xtC.fillStyle = "#ffd84a"; xtC.fillRect(x + dx, y - 3, 1, 2); xtC.fillStyle = f ? "#fff6c8" : "#ffb030"; xtC.fillRect(x + dx, y - 4 + (f === 2 ? 1 : 0), 1, 1); }
  }
  // the real gramophone and bookshelf from the room, as they are placed right now (same pixel size as everywhere)
  var xtFurnC = {};
  function xtFurn(cat) {
    var id = home.placed[cat], it = id && typeof item === "function" ? item(cat, id) : null; if (!it) return null;
    var k = cat + ":" + id;
    if (!xtFurnC[k]) { var im = new Image(); im.src = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + it.w + ' ' + it.h + '" width="' + it.w + '" height="' + it.h + '" shape-rendering="crispEdges">' + it.svg + '</svg>'); xtFurnC[k] = { im: im, w: it.w, h: it.h }; }
    var f = xtFurnC[k]; return f.im.complete && f.im.naturalWidth > 0 ? f : null;
  }
  function xtSlotKinds() { var ks = xtTrayKinds(); if (ks.length <= 9) return ks; var pg = ks.slice(xtPage * 8, xtPage * 8 + 8); if (pg.length === 0) { xtPage = 0; pg = ks.slice(0, 8); } return pg.concat([">"]); }
  function xtDraw(now) {
    if (!xtEl || xtEl.hidden) return;
    var c = xtC, X = xtState(); c.clearRect(0, 0, 180, 135);
    if (xtOk("bg")) c.drawImage(xtI.bg, 0, 0);
    var w = XT.win; c.fillStyle = "#ffffff";
    xtSnow.forEach(function (f) { f.y += f.v; if (f.y > 1) { f.y = 0; f.x = Math.random(); } var x = Math.round(w[0] + f.x * (w[2] - w[0]) + Math.sin(now / 800 + f.d)), y = Math.round(w[1] + f.y * (w[3] - w[1])); c.fillRect(x, y, 1, 1); });
    var fg = xtFurn("gram"), fs = xtFurn("shelf");
    if (fg) c.drawImage(fg.im, 2, 104 - fg.h, fg.w, fg.h);
    if (fs) c.drawImage(fs.im, 186 - fs.w, 104 - fs.h, fs.w, fs.h);
    if (xtOk("tree")) c.drawImage(xtI.tree, 0, 0);
    if (X.lights) XT.bulbs.forEach(function (b, i) {
      var on = (Math.floor(now / 700) + i) % 5 !== 0;
      if (on && xtOk("h" + b[2])) c.drawImage(xtI["h" + b[2]], b[0] - 5, b[1] - 5);
      c.fillStyle = on ? XT.bulbcol[b[2]] : "#8a8a6a"; c.fillRect(b[0], b[1], 1, 2); if (on) { c.fillStyle = "#ffffff"; c.fillRect(b[0], b[1], 1, 1); }
    });
    var dragging = !!xtDrag;
    XT.hooks.forEach(function (h, i) {
      var k = X.hooks[i];
      if (k) xtOrn(k, h[0], h[1], now, xtSway[i]);
      else if (dragging && xtDrag.k !== "star" && Math.floor(now / 300) % 2) { c.fillStyle = "#fff6c8"; c.fillRect(h[0], h[1] - 1, 1, 3); c.fillRect(h[0] - 1, h[1], 3, 1); }
    });
    if (X.star) xtOrn("star", XT.top[0], XT.top[1], now);
    else if (dragging && xtDrag.k === "star" && Math.floor(now / 300) % 2) { c.fillStyle = "#fff6c8"; c.fillRect(XT.top[0] - 1, XT.top[1] - 3, 3, 7); c.fillRect(XT.top[0] - 3, XT.top[1] - 1, 7, 3); }
    var d = new Date(); if (d.getMonth() === 11 && d.getDate() >= 24 && xtOk("presents")) c.drawImage(xtI.presents, 0, 0);
    if (xtOk("switch")) c.drawImage(xtI["switch"], 0, 0);
    c.fillStyle = X.lights ? "#ffd84a" : "#8a8a6a"; c.fillRect(143, X.lights ? 46 : 48, 1, 2);
    var hk = X.done && Math.floor(now / 400) % 2 ? "ham_wow" : now < xtHamT ? "ham_up" : "ham"; if (xtOk(hk)) c.drawImage(xtI[hk], 0, 0);
    if (xtOk("tray")) c.drawImage(xtI.tray, 0, 0);
    xtSlotKinds().forEach(function (k, i) {
      var s = XT.slots[i];
      if (k === ">") { c.fillStyle = "#3a2414"; c.fillRect(s[0] - 3, s[1] - 1, 6, 9); for (var q = 0; q < 4; q++) { c.fillStyle = "#fff0c8"; c.fillRect(s[0] - 2 + q, s[1] + q, 1, 7 - q * 2); } return; }
      var n = xtFree(k); c.globalAlpha = n > 0 ? 1 : .35;
      if (k === "star") { if (xtOk("star")) c.drawImage(xtI.star, s[0] - 8, s[1] - 4); } else xtOrn(k, s[0], s[1] + 1, now, 0);
      c.globalAlpha = 1;
      if (n > 1) xtTxt(String(n), s[0] + 4, s[1] + 2, "#fff6c8");
    });
    if (xtDrag) xtOrn(xtDrag.k, Math.round(xtDrag.x), Math.round(xtDrag.y) - 2, now, 0);
    xtRaf = requestAnimationFrame(xtDraw);
  }
  function xtPos(e) { var r = xtCv.getBoundingClientRect(); return { x: (e.clientX - r.left) / r.width * 180, y: (e.clientY - r.top) / r.height * 135 }; }
  function xtHit(p, box) { return p.x >= box[0] && p.x <= box[2] && p.y >= box[1] && p.y <= box[3]; }
  function xtDown(e) {
    e.preventDefault(); e.stopPropagation(); var p = xtPos(e), X = xtState();
    try { xtCv.setPointerCapture(e.pointerId); } catch (er) { }
    var ks = xtSlotKinds();
    for (var i = 0; i < ks.length; i++) {
      var s = XT.slots[i];
      if (Math.abs(p.x - s[0]) <= 9 && p.y >= 121) {
        if (ks[i] === ">") { xtPage++; return; }
        if (xtFree(ks[i]) > 0) { xtDrag = { k: ks[i], x: p.x, y: p.y, from: -2 }; } else xtMsg("Alle " + (ks[i] === "star" ? "Sterne" : XT.names[ks[i]] + "n").replace("Kugeln", "Kugeln") + " hängen schon.");
        return;
      }
    }
    if (X.star && Math.abs(p.x - XT.top[0]) < 8 && Math.abs(p.y - XT.top[1]) < 8) { X.star = false; xtDrag = { k: "star", x: p.x, y: p.y, from: -1 }; return; }
    var best = -1, bd = 7;
    XT.hooks.forEach(function (h, j) { if (!X.hooks[j]) return; var d = Math.hypot(p.x - h[0], p.y - (h[1] + 5)); if (d < bd) { bd = d; best = j; } });
    if (best >= 0) { xtDrag = { k: X.hooks[best], x: p.x, y: p.y, from: best }; delete X.hooks[best]; return; }
    if (xtHit(p, XT.switchbox)) { X.lights = !X.lights; xtSave(); return; }
    if (xtHit(p, XT.hambox)) { xtHelp(); return; }
  }
  function xtMove(e) { if (!xtDrag) return; var p = xtPos(e); xtDrag.x = p.x; xtDrag.y = p.y; }
  function xtUp(e) {
    if (!xtDrag) return; var p = xtPos(e), X = xtState(), D = xtDrag; xtDrag = null;
    if (D.k === "star") {
      if (Math.hypot(p.x - XT.top[0], p.y - XT.top[1]) < 14) { X.star = true; xtPling(); }
      xtSave(); return;
    }
    var best = -1, bd = 10;
    XT.hooks.forEach(function (h, j) { if (X.hooks[j]) return; var d = Math.hypot(p.x - h[0], p.y - 2 - h[1]); if (d < bd) { bd = d; best = j; } });
    if (best >= 0) { X.hooks[best] = D.k; xtSway[best] = performance.now(); xtPling(); }
    xtSave();
  }
  function xtPling() { try { if (typeof moBlip === "function") { moBlip(1180 + Math.random() * 300, 90); } } catch (e) { } xtCheck(); }
  function xtHelp() {      // Gaston hangs something himself: the star first, then whatever is left in the tray
    var X = xtState(); xtHamT = performance.now() + 700;
    if (!X.star && xtFree("star") > 0) { X.star = true; xtPling(); xtSave(); xtMsg(N() + " setzt den Stern auf die Spitze."); return; }
    var free = XT.hooks.map(function (h, i) { return i; }).filter(function (i) { return !X.hooks[i]; });
    var ks = xtTrayKinds().filter(function (k) { return k !== "star" && xtFree(k) > 0; });
    if (!free.length) { xtMsg("Der Baum ist voll!"); return; }
    if (!ks.length) { xtMsg("Kein Schmuck mehr in der Kiste. Neuer kommt aus dem Adventskalender."); return; }
    var i = free[Math.floor(Math.random() * free.length)], k = ks[Math.floor(Math.random() * ks.length)];
    X.hooks[i] = k; xtSway[i] = performance.now(); xtPling(); xtSave();
  }
  function xtCheck() {
    var X = xtState(), full = XT.hooks.every(function (h, i) { return !!X.hooks[i]; });
    if (full && X.star && !X.done) {
      X.done = true; s.treats++; s.fun = clamp(s.fun + 10); renderNeeds();
      xtMsg("Fertig geschmückt! " + N() + " strahlt und bekommt einen Apfel.");
      try { [660, 880, 1100, 1320].forEach(function (f, i) { setTimeout(function () { moBlip(f, 140); }, i * 120); }); } catch (e) { }
    }
  }
  function xtSave() { xtRoomDraw(); if (window.SudokuSave) window.SudokuSave(); }
  function xtOpen() {
    if (!xtEl) {
      xtEl = xEl("div", "adv-pop xt-pop", scene); xtEl.hidden = true;
      xtCv = xEl("canvas", "adv-cv xt-cv", xtEl); xtCv.width = 180; xtCv.height = 135; xtC = xtCv.getContext("2d");
      xtCap = xEl("div", "adv-cap", xtEl); xtCap.hidden = true;
      var x = xEl("button", "adv-x", xtEl, "×"); x.type = "button"; x.setAttribute("aria-label", "Baum schließen");
      x.addEventListener("click", function (e) { e.stopPropagation(); xtClose(); });
      xtCv.addEventListener("pointerdown", xtDown); xtCv.addEventListener("pointermove", xtMove); xtCv.addEventListener("pointerup", xtUp); xtCv.addEventListener("pointercancel", xtUp);
      xtCv.addEventListener("click", function (e) { e.stopPropagation(); });
      xtEl.addEventListener("pointerdown", function (e) { e.stopPropagation(); });
    }
    xtState(); xtEl.hidden = false; xtMsg(""); cancelAnimationFrame(xtRaf); xtRaf = requestAnimationFrame(xtDraw);
  }
  function xtClose() { if (xtEl) xtEl.hidden = true; cancelAnimationFrame(xtRaf); xtDrag = null; }
  // ---------------- the small tree in the room, in place of the plant
  var xtRoom = null, xtRc;
  function xtRoomDraw() {
    if (!xtRoom || xtRoom.hidden || !xtOk("rtree")) return;
    var c = xtRc, X = xtState(), t = Math.floor(Date.now() / 700);
    c.clearRect(0, 0, 44, 72); c.drawImage(xtI.rtree, 0, 0);
    if (X.lights) XT.rbulbs.forEach(function (b, i) { if ((t + i) % 4) { c.fillStyle = XT.bulbcol[b[2]]; c.fillRect(b[0], b[1], 1, 1); } });
    XT.rhooks.forEach(function (h, i) {       // every ornament from the close-up as a tiny version on the same spot
      var k = X.hooks[i]; if (!k) return; var x = h[0], y = h[1], col = XT.rcol[k];
      function px(dx, dy, cc) { c.fillStyle = cc; c.fillRect(x + dx, y + dy, 1, 1); }
      if (/red|gold|blue|silver|green|pink/.test(k)) { c.fillStyle = col; c.fillRect(x - 1, y, 3, 2); c.fillRect(x, y - 1, 1, 4); px(-1, 0, "#ffffff"); px(0, 2, "#3a2414"); px(0, -2, "#e8c860"); }
      else if (k === "straw" || k === "ginger") { c.fillStyle = col; c.fillRect(x - 1, y, 3, 1); c.fillRect(x, y - 1, 1, 3); if (k === "straw") px(0, 0, "#c83a30"); }
      else if (k === "candle") { c.fillStyle = col; c.fillRect(x, y - 1, 1, 3); px(0, 2, "#e8b840"); if (t % 2) px(0, -2, "#ffd84a"); else px(0, -2, "#fff6c8"); }
      else if (k === "bell") { c.fillStyle = col; c.fillRect(x - 1, y, 3, 2); px(0, -1, col); px(0, 2, "#a8782a"); }
      else if (k === "lantern") { px(0, -1, "#3a3a48"); c.fillStyle = col; c.fillRect(x, y, 2, 2); px(0, 2, "#3a3a48"); px(1, 2, "#3a3a48"); }
      else { c.fillStyle = col; c.fillRect(x - 1, y, 3, 2); px(1, -1, col); }
    });
    if (X.star) { [[2, 0], [1, 1], [2, 1], [3, 1], [0, 2], [1, 2], [2, 2], [3, 2], [4, 2], [1, 3], [2, 3], [3, 3], [1, 4], [3, 4]].forEach(function (q) { c.fillStyle = q[0] === 1 && q[1] < 3 ? "#fff0a0" : "#f8d040"; c.fillRect(20 + q[0], 1 + q[1], 1, 1); }); }
  }
  function xtRoomSync() {
    var slot = document.getElementById("slot-plant"); if (!slot) return;
    var on = xtSeason();
    if (on && !xtRoom) {
      xtRoom = xEl("button", "xt-room", slot.parentElement); xtRoom.type = "button"; xtRoom.setAttribute("aria-label", "Weihnachtsbaum");
      var rcv = xEl("canvas", "", xtRoom); rcv.width = 44; rcv.height = 72; xtRc = rcv.getContext("2d");
      xtRoom.addEventListener("click", function (e) { e.stopPropagation(); if (!decor) xtOpen(); });
    }
    if (xtRoom) {
      xtRoom.hidden = !on; slot.style.visibility = on ? "hidden" : "";
      var bx = (typeof L !== "undefined" && L.plant) ? L.plant : { x: 176, bottom: 109 };
      xtRoom.style.left = gx(bx.x - 22); xtRoom.style.top = gy(bx.bottom + 2 - 72); xtRoom.style.width = gx(44);
      xtRoomDraw();
    }
  }
  setInterval(function () { xtRoomSync(); }, 700);
  try { xtRoomSync(); } catch (e) { }
  window.__xtree = { open: xtOpen, close: xtClose, gift: xtGift, help: xtHelp, st: function () { return xtState(); } };
