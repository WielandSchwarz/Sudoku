
  // ---------------------------------------------------------------- Sudoku skins: Normal, Weihnachtsstube, Schneenacht (picked at the very bottom of the Sudoku screen)
  (function () {
    var app = document.getElementById("app"); if (!app) return;
    var A = /*SKINART*/, root = document.documentElement, KEY = "sudoku-skin";
    var SK = [["normal", "Normal"], ["stube", "Weihnachtsstube"], ["nacht", "Schneenacht"]];
    var css = '' +
      '.xm-garland,.xm-hat,.xm-holly{display:none}' +
      'html.skin-stube .xm-garland,html.skin-nacht .xm-garland{display:block;height:22px;margin:-8px -16px 0;background:url("' + A.garland + '") repeat-x 0 0/66px 22px;image-rendering:pixelated}' +
      'html.skin-stube #app h1,html.skin-nacht #app h1{position:relative}' +
      'html.skin-stube .xm-hat,html.skin-nacht .xm-hat{display:block;position:absolute;left:-9px;top:-13px;width:28px;height:20px;background:url("' + A.hat + '") no-repeat 0 0/28px 20px;image-rendering:pixelated;transform:rotate(-14deg);pointer-events:none}' +
      'html.skin-stube .xm-holly,html.skin-nacht .xm-holly{display:block;position:absolute;width:48px;height:36px;background:url("' + A.holly + '") no-repeat 0 0/48px 36px;image-rendering:pixelated;z-index:6;pointer-events:none}' +
      '.xm-holly.tl{left:-16px;top:-20px}.xm-holly.br{right:-16px;bottom:-16px;transform:scaleX(-1)}' +
      // Weihnachtsstube
      'html.skin-stube #app{--paper:#fffaf3;--sheet:#fffdf8;--ink:#3a1e12;--muted:#8a5a48;--rule:#ecd4c0;--rule-strong:#b8262e;--pen:#2e7d4a;--line:#fbefe6;--same:#f8dccc;--sel:#f3b4a8;--chip:#f6e8dc;--chip-on:#b8262e;--chip-on-fg:#fff}' +
      'html.skin-stube.sud-vis,html.skin-stube.sud-vis body{background:#fffaf3 url("' + A.snow + '") repeat 0 0/80px 80px}' +
      'html.skin-stube #app .board{border:3px solid #b8262e;box-shadow:0 0 0 3px #f0c040,0 0 0 5px #2e5e34;border-radius:4px}' +
      'html.skin-stube #app .cell.c2,html.skin-stube #app .cell.c5{border-right:2px solid #2e5e34}html.skin-stube #app .cell.r2,html.skin-stube #app .cell.r5{border-bottom:2px solid #2e5e34}' +
      'html.skin-stube #app .newbtn{background:#b8262e;color:#fff;box-shadow:none}' +
      'html.skin-stube #app .key{box-shadow:inset 0 0 0 1.5px #e8c8b0;background:#fffdf8;color:#2e7d4a}' +
      'html.skin-stube #app h1{color:#b8262e}' +
      // Schneenacht
      'html.skin-nacht #app{--paper:#1c2450;--sheet:#fbf8ff;--ink:#1c2450;--muted:#b8c4ec;--rule:#d4dcf4;--rule-strong:#2e3c78;--pen:#c8262e;--line:#eef2ff;--same:#dce6ff;--sel:#b8ccff;--chip:#2e3c78;--chip-on:#f0c040;--chip-on-fg:#1c2450}' +
      'html.skin-nacht.sud-vis,html.skin-nacht.sud-vis body{background:#1c2450 url("' + A.snowN + '") repeat 0 0/80px 80px}' +
      'html.skin-nacht #app{color:#fbf8ff}html.skin-nacht #app header h1{color:#fff6c8}html.skin-nacht #app .meta{color:#b8c4ec}' +
      'html.skin-nacht #app .iconbtn{background:#2e3c78;color:#fff6c8}' +
      'html.skin-nacht #app .board{border:3px solid #f0c040;box-shadow:0 0 0 3px #1c2450,0 0 0 5px #fbf8ff;border-radius:4px}' +
      'html.skin-nacht #app .cell{color:#1c2450}html.skin-nacht #app .cell.user{color:#c8262e}' +
      'html.skin-nacht #app .cell.c2,html.skin-nacht #app .cell.c5{border-right:2px solid #2e3c78}html.skin-nacht #app .cell.r2,html.skin-nacht #app .cell.r5{border-bottom:2px solid #2e3c78}' +
      'html.skin-nacht #app .key{background:#2e3c78;color:#fff6c8;box-shadow:inset 0 0 0 1.5px #4a5aa0}html.skin-nacht #app .key.active{background:#f0c040;color:#1c2450}' +
      'html.skin-nacht #app .tool{background:#2e3c78;color:#fbf8ff}' +
      'html.skin-nacht #app .kind{color:#fbf8ff}html.skin-nacht #app .kind[aria-pressed="true"]{background:#f0c040;color:#1c2450}html.skin-nacht #app .kinds{background:#2e3c78}' +
      'html.skin-nacht #app .diff-select select{background:#2e3c78;color:#fbf8ff}html.skin-nacht #app .diff-select::after{border-color:#fbf8ff}' +
      'html.skin-nacht #app .newbtn{background:#f0c040;color:#1c2450;box-shadow:none}' +
      'html.skin-nacht #app .status,html.skin-nacht #app .help,html.skin-nacht #app .options,html.skin-nacht #app .opt-text span{color:#b8c4ec}html.skin-nacht #app .options{background:#2e3c78}' +
      'html.skin-nacht #app .memo label{color:#b8c4ec}html.skin-nacht #app .memo textarea{background:#fbf8ff;color:#1c2450}' +
      // the picker at the bottom
      '.skin-row{display:flex;flex-direction:column;align-items:center;gap:6px;margin:18px 0 6px}' +
      '.skin-row .skin-lbl{font-size:.78rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}' +
      '.skin-row .kinds{flex-wrap:wrap;justify-content:center}' +
      '.skin-b{font:inherit;font-size:.88rem;border:0;border-radius:999px;padding:6px 14px;background:transparent;color:var(--ink);cursor:pointer}' +
      '.skin-b[aria-pressed="true"]{background:var(--sheet);box-shadow:0 1px 3px rgba(43,29,18,.18);font-weight:600}' +
      'html.skin-nacht #app .skin-b{color:#fbf8ff}html.skin-nacht #app .skin-b[aria-pressed="true"]{background:#f0c040;color:#1c2450}';
    var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    var g = document.createElement("div"); g.className = "xm-garland"; app.insertBefore(g, app.firstChild);
    var h1 = app.querySelector("h1"); if (h1) { var hat = document.createElement("i"); hat.className = "xm-hat"; h1.appendChild(hat); }
    var bw = app.querySelector(".board-wrap"); if (bw) ["tl", "br"].forEach(function (c) { var d = document.createElement("i"); d.className = "xm-holly " + c; bw.appendChild(d); });
    var row = document.createElement("div"); row.className = "skin-row";
    row.innerHTML = '<span class="skin-lbl">Design</span><div class="kinds skin-kinds" role="group" aria-label="Design">' + SK.map(function (k) { return '<button type="button" class="skin-b" data-skin="' + k[0] + '">' + k[1] + '</button>'; }).join("") + '</div>';
    app.appendChild(row);
    function apply(k) {
      SK.forEach(function (x) { root.classList.toggle("skin-" + x[0], x[0] === k && k !== "normal"); });
      row.querySelectorAll("[data-skin]").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.skin === k ? "true" : "false"); });
      var m = document.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute("content", k === "nacht" ? "#1c2450" : k === "stube" ? "#fffaf3" : "#ffffff");
    }
    var cur = "normal"; try { cur = localStorage.getItem(KEY) || "normal"; } catch (e) { }
    if (!SK.some(function (x) { return x[0] === cur; })) cur = "normal";
    apply(cur);
    function vis() { root.classList.toggle("sud-vis", !app.hidden); }
    new MutationObserver(vis).observe(app, { attributes: true, attributeFilter: ["hidden"] }); vis();
    row.addEventListener("click", function (e) {
      var b = e.target.closest("[data-skin]"); if (!b) return;
      cur = b.dataset.skin; apply(cur); try { localStorage.setItem(KEY, cur); } catch (er) { }
    });
  })();
