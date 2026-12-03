
  // ---------------------------------------------------------------- Advent calendar: a snowy wooden house with 24 doors to open
  // Today's door glows; doors of past days that were missed can still be opened, future doors stay shut.
  var ADV_PICS = /*ADVENTPICS*/;
  var advEl = null, advPic = null, advCv, advC, advCap, advRaf = 0, advAnim = null, advShake = null, advMsgT = 0;
  var ADV_X0 = 28, ADV_Y0 = 37, ADV_DW = 19, ADV_DH = 19, ADV_SX = 21, ADV_SY = 23;
  var ADV_COL = [["#c8463c", "#a8302a", "#e8706a", "#fff6e0"], ["#3e7a4a", "#2c5a36", "#5a9a62", "#fff6e0"], ["#e8b84a", "#c8922a", "#f6d880", "#3a2414"], ["#3e6a9a", "#2c4e78", "#5a8ac0", "#fff6e0"], ["#f4ead4", "#d8c8a8", "#ffffff", "#3a2414"]];
  var advSnow = []; for (var ai = 0; ai < 46; ai++) advSnow.push({ x: Math.random() * 180, y: Math.random() * 135, v: .15 + Math.random() * .25, d: Math.random() * 6 });
  var advStars = []; for (ai = 0; ai < 22; ai++) advStars.push([Math.floor(Math.random() * 180), Math.floor(Math.random() * 30), Math.random() * 6]);
  function advToday() { var d = new Date(); return d.getMonth() === 11 ? d.getDate() : garden.advent.opened.length + 1; }
  function advState() { var y = new Date().getFullYear(); if (garden.advent.year !== y) garden.advent = { year: y, opened: [] }; if (!garden.advent.got) garden.advent.got = {}; return garden.advent; }
  function advDoor(n) { var i = n - 1; return { x: ADV_X0 + (i % 6) * ADV_SX, y: ADV_Y0 + Math.floor(i / 6) * ADV_SY }; }
  function advCol(n) { return ADV_COL[(n * 7 + Math.floor((n - 1) / 6)) % 5]; }
  function aR(x, y, w, h, c) { advC.fillStyle = c; advC.fillRect(x, y, w, h); }
  function aTxt(s, x, y, col) { advC.fillStyle = col; for (var i = 0; i < s.length; i++) { var g = PF[s[i]]; if (!g) { x += 4; continue; } var rows = g.split(","); rows.forEach(function (r, yy) { for (var xx = 0; xx < r.length; xx++) if (r[xx] === "1") advC.fillRect(x + xx, y + yy, 1, 1); }); x += rows[0].length + 1; } }
  function aTw(s) { var w = 0; for (var i = 0; i < s.length; i++) w += (PF[s[i]] ? PF[s[i]].split(",")[0].length : 3) + 1; return w - 1; }
  // small pixel icons for what was behind a door (8 x 8)
  var ADV_ICON = {
    apple: ["...gg...", "....g...", ".rrrrrr.", "rrwrrrrr", "rrrrrrrr", "rrrrrrrr", ".rrrrrr.", "..rrrr.."],
    nut: ["...gg...", "..bbbb..", ".bBBBBb.", "bBBBBBBb", "bBBBBBBb", ".bBBBBb.", "..bBBb..", "...bb..."],
    seed: [".cccccc.", ".cGGGGc.", ".cGggGc.", ".cG.gGc.", ".cccccc.", ".cTTTTc.", ".cccccc.", "........"],
    furn: ["..y..y..", "...yy...", "rrryyrrr", "rrryyrrr", "yyyyyyyy", "rrryyrrr", "rrryyrrr", "rrryyrrr"],
    star: ["...yy...", "...yy...", "yyyyyyyy", ".yyyyyy.", "..yyyy..", ".yy..yy.", ".y....y.", "........"]
  };
  var ADV_PAL = { g: "#4e8a34", r: "#e2382e", w: "#ff8a8a", b: "#6a3e1a", B: "#b07a40", c: "#f4ead4", G: "#a8dc6a", T: "#c8a070", y: "#ffd84a" };
  function aIcon(k, x, y) { (ADV_ICON[k] || ADV_ICON.star).forEach(function (row, yy) { for (var xx = 0; xx < 8; xx++) { var ch = row[xx]; if (ch !== ".") aR(x + xx, y + yy, 1, 1, ADV_PAL[ch]); } }); }
  function advDrawDoor(n, now) {
    var A = advState(), p = advDoor(n), x = p.x, y = p.y, col = advCol(n), open = A.opened.indexOf(n) >= 0, today = advToday();
    if (advShake && advShake.n === n && now - advShake.t < 300) x += (Math.floor((now - advShake.t) / 50) % 2 ? 1 : -1);
    var anim = advAnim && advAnim.n === n ? Math.min(4, Math.floor((now - advAnim.t) / 80)) : -1;
    aR(x - 1, y - 1, ADV_DW + 2, ADV_DH + 2, "#3a2414");
    if (open || anim >= 0) {
      aR(x, y, ADV_DW, ADV_DH, "#5a3a22"); aR(x, y, ADV_DW, 2, "#3e2614"); aR(x, y, 1, ADV_DH, "#3e2614");
      var k = (A.got[n] || "star").split(":")[0], rise = anim >= 0 && anim < 4 ? 4 - anim : 0;
      aIcon(k, x + 7, y + 6 + rise);
      var w = anim >= 0 && anim < 4 ? [15, 11, 7, 4][anim] : 4;          // the door panel swings open on its left hinge
      aR(x, y - (w < 15 ? 1 : 0), w, ADV_DH + (w < 15 ? 2 : 0), col[1]); aR(x, y, 1, ADV_DH, col[2]);
      if (w > 6) aTxt(String(n), x + Math.max(1, Math.round((w - aTw(String(n))) / 2)), y + 6, col[3]);
      aR(x + w, y - 1, 1, ADV_DH + 2, "#3a2414");
    } else {
      aR(x, y, ADV_DW, ADV_DH, col[0]); aR(x, y, ADV_DW, 1, col[2]); aR(x, y, 1, ADV_DH, col[2]); aR(x, y + ADV_DH - 1, ADV_DW, 1, col[1]); aR(x + ADV_DW - 1, y, 1, ADV_DH, col[1]);
      var s = String(n); aTxt(s, x + Math.round((ADV_DW - aTw(s)) / 2), y + 6, col[3]);
      aR(x + ADV_DW - 4, y + ADV_DH - 4, 2, 1, "#ffd84a");                 // the little knob
      if (n % 3 === 1) { aR(x + 2, y + 2, 2, 1, "#4e8a34"); aR(x + 4, y + 2, 1, 1, "#e2382e"); }
      if (n <= today && Math.floor(now / 450) % 2) { advC.strokeStyle = "#ffe08a"; advC.lineWidth = 1; advC.strokeRect(x - 1.5, y - 1.5, ADV_DW + 3, ADV_DH + 3); }
    }
  }
  function advDraw(now) {
    if (!advEl || advEl.hidden) return;
    var c = advC; c.clearRect(0, 0, 180, 135);
    aR(0, 0, 180, 40, "#1c2450"); aR(0, 40, 180, 50, "#22305e"); aR(0, 90, 180, 45, "#283464");
    advStars.forEach(function (s) { if (Math.sin(now / 600 + s[2]) > -.3) aR(s[0], s[1], 1, 1, "#fff6c8"); });
    aR(152, 8, 6, 6, "#fff6c8"); aR(151, 9, 8, 4, "#fff6c8"); aR(155, 7, 5, 5, "#1c2450"); aR(154, 8, 6, 3, "#1c2450");      // moon
    // the house: chimney, snowy roof, wooden front
    aR(126, 8, 10, 18, "#3a2414"); aR(127, 9, 8, 17, "#a8463c"); aR(127, 9, 8, 2, "#ffffff");
    for (var y = 6; y <= 33; y++) { var hw = Math.round((y - 6) * 72 / 27); aR(90 - hw - 1, y, hw * 2 + 2, 1, "#3a2414"); if (y > 6) aR(90 - hw, y, hw * 2, 1, y < 13 ? "#ffffff" : (y % 4 === 0 ? "#7a3a26" : "#9a4a30")); }
    for (y = 13; y <= 33; y += 1) { var hw2 = Math.round((y - 6) * 72 / 27); aR(90 - hw2, y, 3, 1, "#ffffff"); aR(90 + hw2 - 3, y, 3, 1, "#ffffff"); }
    aR(84, 15, 12, 12, "#3a2414"); aR(85, 16, 10, 10, "#ffd870"); aR(89, 16, 1, 10, "#3a2414"); aR(85, 20, 10, 1, "#3a2414");     // round attic window
    aR(18, 33, 144, 96, "#3a2414"); aR(19, 34, 142, 94, "#c87a4a");
    for (y = 36; y < 128; y += 5) aR(19, y, 142, 1, "#b0683c");
    aR(16, 32, 148, 3, "#ffffff"); aR(16, 35, 148, 1, "#dde6f0");                                                          // snow on the eaves
    for (var gx = 22; gx < 160; gx += 9) { aR(gx, 36, 2, 2, "#3e7a4a"); aR(gx + 2, 37, 1, 1, "#e2382e"); }                // garland
    for (var n = 1; n <= 24; n++) advDrawDoor(n, now);
    aR(0, 127, 180, 8, "#ffffff"); aR(0, 127, 180, 1, "#dde6f0");
    for (var bx = 6; bx < 180; bx += 23) aR(bx, 126, 7, 2, "#ffffff");
    advSnow.forEach(function (f) { f.y += f.v; f.x += Math.sin(now / 900 + f.d) * .12; if (f.y > 135) { f.y = -2; f.x = Math.random() * 180; } aR(Math.round(f.x), Math.round(f.y), 1, 1, "#ffffff"); });
    // smoke from the chimney
    for (var k = 0; k < 3; k++) { var t = (now / 1400 + k / 3) % 1; aR(Math.round(131 + Math.sin(t * 6) * 2), Math.round(6 - t * 10), 2, 2, "rgba(230,236,245," + (1 - t).toFixed(2) + ")"); }
    advRaf = requestAnimationFrame(advDraw);
  }
  function advMsg(t) { if (!advCap) return; advCap.textContent = t; advCap.hidden = !t; clearTimeout(advMsgT); if (t) advMsgT = setTimeout(function () { advCap.hidden = true; }, 3200); }
  function advTap(e) {
    var r = advCv.getBoundingClientRect(), px = (e.clientX - r.left) / r.width * 180, py = (e.clientY - r.top) / r.height * 135;
    for (var n = 1; n <= 24; n++) {
      var p = advDoor(n); if (px < p.x - 1 || px > p.x + ADV_DW + 1 || py < p.y - 1 || py > p.y + ADV_DH + 1) continue;
      var A = advState(), today = advToday();
      if (A.opened.indexOf(n) >= 0) { var g = A.got[n]; advShowPic(n, g ? "Dazu gab es " + advName(g) + "." : ""); return; }
      if (n > today) { advShake = { n: n, t: performance.now() }; advMsg("Erst am " + n + ". Dezember"); return; }
      advOpenDoor(n); return;
    }
  }
  function advName(g) { var k = g.split(":"); return k[0] === "apple" ? "ein Apfel" : k[0] === "nut" ? "eine Haselnuss" : k[0] === "seed" ? (CROPS[k[1]] ? "ein Tütchen " + CROPS[k[1]].name + "-Samen" : "Samen") : k[0] === "furn" ? (k.slice(1).join(":") || "etwas für dein Zuhause") : "eine Überraschung"; }
  function advOpenDoor(n) {
    var A = advState(); if (A.opened.indexOf(n) >= 0) return;
    A.opened.push(n);
    var r = Math.random(), got, what;
    if (r < 0.4) { s.treats++; got = "apple"; what = "einen Apfel"; }
    else if (r < 0.75) { var gr_ = seedOrFurn(); if (gr_.none) { s.treats++; got = "apple"; what = "einen Apfel"; } else { got = gr_.seed ? "seed:" + gr_.seed : "furn:" + gr_.furn.name; what = gr_.text; } }
    else { garden.harvest.nut++; renderFoods(); got = "nut"; what = "eine Haselnuss"; }
    A.got[n] = got; advAnim = { n: n, t: performance.now() };
    renderNeeds(); renderFest(); if (window.SudokuSave) window.SudokuSave();
    try { if (typeof moBlip === "function") { moBlip(880, 90); setTimeout(function () { moBlip(1320, 140); }, 260); } } catch (er) { }
    var orn = typeof xtGift === "function" ? xtGift() : "";
    setTimeout(function () { advShowPic(n, N() + " findet " + what + "." + (orn ? " Neu für den Baum: " + orn + "." : "")); }, 520);
    if (!busy && !s.asleep) act("look", async function () { front({ eyes: "wide", ears: "up", mouth: "open", paws: "up" }); pulse("bighop", 620); await wait(650); front({ eyes: "happy", mouth: "grin", paws: "down", blush: true }); await wait(500); });
  }
  // behind every door: a little winter picture of the hamster (and friends), shown big; tap to go back to the calendar
  function advShowPic(n, sub) {
    var P = ADV_PICS[n - 1]; if (!P || !advEl) return;
    if (!advPic) { advPic = xEl("div", "adv-pic", advEl); advPic.addEventListener("click", function (e) { e.stopPropagation(); advPic.hidden = true; }); }
    advPic.innerHTML = '<div class="adv-card"><img src="' + P.img + '" alt=""><p class="adv-t">' + n + '. ' + P.t + '</p>' + (sub ? '<p class="adv-s">' + sub + '</p>' : "") + '</div>';
    advPic.hidden = false; advMsg("");
  }
  function advOpen() {
    if (!advEl) {
      advEl = xEl("div", "adv-pop", scene); advEl.hidden = true;
      advCv = xEl("canvas", "adv-cv", advEl); advCv.width = 180; advCv.height = 135; advC = advCv.getContext("2d");
      advCap = xEl("div", "adv-cap", advEl); advCap.hidden = true;
      var x = xEl("button", "adv-x", advEl, "×"); x.type = "button"; x.setAttribute("aria-label", "Kalender schließen");
      x.addEventListener("click", function (e) { e.stopPropagation(); advClose(); });
      advCv.addEventListener("click", function (e) { e.stopPropagation(); advTap(e); });
      advEl.addEventListener("pointerdown", function (e) { e.stopPropagation(); });
    }
    advState(); advEl.hidden = false; advMsg(""); cancelAnimationFrame(advRaf); advRaf = requestAnimationFrame(advDraw);
  }
  function advClose() { if (advPic) advPic.hidden = true; if (advEl) advEl.hidden = true; cancelAnimationFrame(advRaf); advAnim = null; }
  // the calendar on the wall: a little wooden house on a string, its 24 tiny doors show what is open; today's door blinks
  adventSVG = function () {
    var A = advState(), today = advToday(), K = "#3a2414", o = "";
    function r(x, y, w, h, c, cls) { o += '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + c + '"' + (cls ? ' class="' + cls + '"' : "") + '/>'; }
    r(11, 0, 2, 1, "#a8a8b0");                                                      // nail
    for (var k = 0; k < 5; k++) { r(10 - k, 1 + k, 1, 1, K); r(13 + k, 1 + k, 1, 1, K); }   // string
    for (var y = 4; y <= 10; y++) { var hw = Math.round((y - 3) * 11 / 7); r(12 - hw - 1, y, hw * 2 + 2, 1, K); if (y < 10) r(12 - hw, y, hw * 2, 1, y < 7 ? "#ffffff" : "#9a4a30"); }
    r(11, 6, 2, 2, "#ffd870"); r(11, 3, 2, 1, "#ffd84a");                           // attic window, star on top
    r(1, 10, 22, 20, K); r(2, 11, 20, 18, "#c87a4a");
    for (y = 14; y < 29; y += 4) r(2, y - 1, 20, 1, "#b0683c");
    r(0, 10, 24, 1, "#ffffff");                                                     // snow on the eaves
    for (var n = 1; n <= 24; n++) {
      var i = n - 1, x = 3 + (i % 6) * 3, yy = 12 + Math.floor(i / 6) * 4, col = advCol(n);
      if (A.opened.indexOf(n) >= 0) { r(x, yy, 2, 3, "#5a3a22"); r(x + (n % 2), yy + 1, 1, 1, "#ffd84a"); }
      else { r(x, yy, 2, 3, col[0]); r(x, yy, 2, 1, col[2]); if (n <= today) r(x, yy, 2, 3, "#ffe08a", "adv-now"); }
    }
    r(3, 28, 18, 1, "#3e7a4a"); r(6, 28, 1, 1, "#e2382e"); r(12, 28, 1, 1, "#e2382e"); r(18, 28, 1, 1, "#e2382e");   // garland at the bottom
    return '<svg viewBox="0 0 24 30" aria-hidden="true" shape-rendering="crispEdges">' + o + '</svg>';
  };
  openAdvent = advOpen;
  window.__advent = { open: advOpen, door: function (n) { advOpenDoor(n); }, close: advClose };
  // in the Christmas season (Advent until Christmas) Gaston wears a Santa hat; the captain's cap or the bee suit still win
  var XMAS_HAT = /*XMASHAT*/;
  function xmasHatOn() { var f = festival(); return f === "advent" || f === "weihnachten"; }
  var _x_outfit = outfitPart;
  outfitPart = function (part) {
    if ((part === "hat" || part === "hat_back") && xmasHatOn() && !(typeof capOn === "function" && capOn()) && !(typeof beeSuit !== "undefined" && beeSuit)) return XMAS_HAT[part];
    return _x_outfit(part);
  };
  try { renderFest(); } catch (e) { }
