(function () {
  var MOTION = !matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (MOTION) document.documentElement.classList.add("motion");
  var params = new URLSearchParams(location.search);
  if (params.get("shot") === "1") document.documentElement.classList.add("shot");

  var KEY = "jy-lang";
  var lang = params.get("lang") || localStorage.getItem(KEY) || "en";

  function swapAttrs(sel, attr, dataName) {
    document.querySelectorAll(sel).forEach(function (el) {
      var zh = el.getAttribute(dataName);
      if (zh == null) return;
      var store = "en" + attr;
      if (el.dataset[store] === undefined) el.dataset[store] = el.getAttribute(attr) || "";
      el.setAttribute(attr, lang === "zh" ? zh : el.dataset[store]);
    });
  }

  function splitHeadline(el) {
    var idx = 0;
    var zh = document.documentElement.lang === "zh";
    el.setAttribute("aria-label", el.textContent);
    el.style.setProperty("--d", (el.dataset.d || 0) + "ms");
    function walk(node) {
      [].slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var f = document.createDocumentFragment();
          if (zh) {
            n.textContent.split("").forEach(function (ch) {
              var s = document.createElement("span");
              s.className = "c";
              s.setAttribute("aria-hidden", "true");
              s.style.setProperty("--i", idx++);
              s.textContent = ch;
              f.appendChild(s);
            });
          } else {
            n.textContent.split(/(\s+)/).forEach(function (w) {
              if (!w) return;
              if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(" ")); return; }
              var ws = document.createElement("span");
              ws.className = "w";
              ws.setAttribute("aria-hidden", "true");
              w.split("").forEach(function (ch) {
                var s = document.createElement("span");
                s.className = "c";
                s.style.setProperty("--i", idx++);
                s.textContent = ch;
                ws.appendChild(s);
              });
              f.appendChild(ws);
            });
          }
          node.replaceChild(f, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR") walk(n);
      });
    }
    walk(el);
  }

  function apply(l) {
    var first = !document.documentElement.dataset.ready;
    function swap() {
      lang = l;
      document.documentElement.lang = l === "zh" ? "zh" : "en";
      document.querySelectorAll("[data-zh]").forEach(function (el) {
        if (el.dataset.en === undefined) el.dataset.en = el.innerHTML;
        el.innerHTML = l === "zh" ? el.dataset.zh : el.dataset.en;
      });
      document.querySelectorAll("[data-split]").forEach(splitHeadline);
      var title = document.querySelector("title");
      if (title && title.dataset.zh) {
        if (title.dataset.en === undefined) title.dataset.en = title.textContent;
        title.textContent = l === "zh" ? title.dataset.zh : title.dataset.en;
      }
      swapAttrs("[data-zh-content]", "content", "data-zh-content");
      swapAttrs("[data-zh-alt]", "alt", "data-zh-alt");
      document.querySelectorAll("[data-zh-ph]").forEach(function (el) {
        if (el.dataset.enPh === undefined) el.dataset.enPh = el.getAttribute("placeholder") || "";
        el.setAttribute("placeholder", l === "zh" ? el.dataset.zhPh : el.dataset.enPh);
      });
      var locale = document.querySelector('meta[property="og:locale"]');
      if (locale) locale.setAttribute("content", l === "zh" ? "zh_CN" : "en_AU");
      document.querySelectorAll(".lang button").forEach(function (b) {
        b.setAttribute("aria-pressed", b.dataset.l === l ? "true" : "false");
      });
    }
    if (first || !MOTION) swap();
    else {
      document.body.classList.add("swap");
      setTimeout(function () {
        swap();
        requestAnimationFrame(function () {
          document.body.classList.remove("swap");
        });
      }, 220);
    }
    document.documentElement.dataset.ready = "1";
    try { localStorage.setItem(KEY, l); } catch (e) {}
  }

  document.querySelectorAll(".lang button").forEach(function (b) {
    b.addEventListener("click", function () { apply(b.dataset.l); });
  });

  var bg = document.querySelector(".burger");
  var links = document.querySelector(".links");
  if (bg && links) {
    bg.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      bg.classList.toggle("open", open);
      bg.setAttribute("aria-expanded", open ? "true" : "false");
    });
    links.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { links.classList.remove("open"); });
    });
  }

  document.querySelectorAll(".seg").forEach(function (s) {
    s.addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b) return;
      s.querySelectorAll("button").forEach(function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      var input = s.parentNode.querySelector("input[data-seg]");
      if (input) input.value = b.dataset.val || b.textContent.trim();
    });
  });

  function filterTo(cat) {
    document.querySelectorAll(".sub .chip").forEach(function (x) {
      x.setAttribute("aria-pressed", x.dataset.cat === cat ? "true" : "false");
    });
    document.querySelectorAll(".card[data-cat]").forEach(function (card) {
      card.hidden = cat !== "all" && card.dataset.cat !== cat;
    });
    document.querySelectorAll("[data-show]").forEach(function (p) {
      p.hidden = p.dataset.show !== cat;
    });
    var empty = document.querySelector("[data-empty]");
    if (empty) {
      var any = false;
      document.querySelectorAll(".card[data-cat]").forEach(function (c) { if (!c.hidden) any = true; });
      empty.hidden = any || cat === "architectural" || cat === "religious";
    }
  }
  document.querySelectorAll(".sub .chip").forEach(function (c) {
    c.addEventListener("click", function () { filterTo(c.dataset.cat || "all"); });
  });
  if (document.querySelector(".sub .chip")) filterTo(params.get("cat") || "all");

  var form = document.querySelector("form.form");
  if (form) {
    var catSel = form.querySelector("select[name=category]");
    if (catSel && params.get("category")) {
      Array.prototype.forEach.call(catSel.options, function (o) {
        if (o.value === params.get("category")) o.selected = true;
      });
    }
    var item = params.get("item");
    var itemInput = form.querySelector("input[name=item]");
    if (item && itemInput) itemInput.value = item;
    var note = document.getElementById("item-note");
    if (item && note) {
      note.hidden = false;
      note.dataset.en = "Enquiry about: " + item;
      note.dataset.zh = "询价产品：" + (params.get("item_zh") || item);
      note.innerHTML = note.dataset.en;
    }
    var file = form.querySelector("input[type=file]");
    var fileLabel = form.querySelector("[data-file-label]");
    if (file && fileLabel) {
      file.addEventListener("change", function () {
        var name = file.files && file.files[0] ? file.files[0].name : "";
        if (fileLabel.dataset.en === undefined) fileLabel.dataset.en = fileLabel.innerHTML;
        if (fileLabel.dataset.zh === undefined) fileLabel.dataset.zh = fileLabel.getAttribute("data-zh") || fileLabel.dataset.en;
        if (name) {
          fileLabel.innerHTML = name;
        } else {
          fileLabel.innerHTML = lang === "zh" ? fileLabel.dataset.zh : fileLabel.dataset.en;
        }
      });
    }
    form.addEventListener("submit", function (e) {
      var endpoint = (form.getAttribute("data-endpoint") || "").trim();
      var ready = endpoint && endpoint.indexOf("TODO") === -1 && endpoint.indexOf("http") === 0;
      if (ready) return;
      e.preventDefault();
      var data = new FormData(form);
      var lines = [];
      data.forEach(function (v, k) {
        if (k === "bot-field" || k === "form-name" || v instanceof File) return;
        lines.push(k + ": " + v);
      });
      if (file && file.files && file.files[0]) {
        lines.push("reference image: " + file.files[0].name + " (please attach the file to this email)");
      }
      var mail = form.getAttribute("data-mail") || "397816861@qq.com";
      var subject = lang === "zh" ? "嘉阳雕塑询价" : "Jiayang sculpture quote";
      var body = lines.join("\n");
      window.location.href = "mailto:" + mail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      var ok = form.querySelector(".ok");
      if (ok) form.classList.add("sent");
    });
  }

  document.querySelectorAll(".thumbs .ph").forEach(function (th) {
    th.addEventListener("click", function () {
      var img = th.querySelector("img");
      var main = document.querySelector(".gal .main img");
      var source = document.querySelector(".gal .main source");
      if (!img || !main) return;
      main.src = img.src;
      main.alt = img.alt;
      if (source) source.srcset = img.src.replace(/\.jpe?g$/i, ".webp");
      document.querySelectorAll(".thumbs .ph").forEach(function (x) { x.classList.toggle("on", x === th); });
    });
  });

  apply(lang === "zh" ? "zh" : "en");

  var story = document.querySelector(".story");
  var steps = story ? [].slice.call(story.querySelectorAll(".step")) : [];
  var slides = story ? [].slice.call(story.querySelectorAll(".sl")) : [];
  var pars = [].slice.call(document.querySelectorAll("[data-par]"));
  var navEl = document.querySelector(".nav");
  var ticking = false;
  var lastIdx = -1;
  function clamp(v) { return Math.max(0, Math.min(1, v)); }
  function frame() {
    ticking = false;
    var y = window.scrollY;
    var vh = window.innerHeight;
    document.documentElement.classList.toggle("scrolled", y > 10);
    if (navEl) navEl.classList.toggle("scrolled", y > 10);
    if (!MOTION) return;
    pars.forEach(function (el) {
      var host = el.parentNode.getBoundingClientRect();
      if (host.bottom < -200 || host.top > vh + 200) return;
      var off = (host.top + host.height / 2) - vh / 2;
      el.style.setProperty("--py", (off * parseFloat(el.dataset.par)).toFixed(1));
    });
    if (story && steps.length && getComputedStyle(story.querySelector(".pin")).position === "sticky") {
      var r = story.getBoundingClientRect();
      var tot = r.height - (vh - 64);
      var sp = clamp(-r.top / (tot || 1));
      story.style.setProperty("--sp", sp.toFixed(3));
      var idx = Math.max(0, Math.min(steps.length - 1, Math.floor(sp * steps.length * 0.999)));
      if (idx !== lastIdx) {
        lastIdx = idx;
        steps.forEach(function (s, i) {
          s.classList.toggle("on", i === idx);
          s.classList.toggle("past", i < idx);
        });
        slides.forEach(function (s, i) { s.classList.toggle("on", i === idx); });
      }
    }
  }
  function onScroll() {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(frame);
    }
  }
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  frame();

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("in-view");
          e.target.classList.add("seen");
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    document.querySelectorAll(".rv,.rv-g,[data-split],.card,.pg a").forEach(function (el) { io.observe(el); });
  }
  document.querySelectorAll("[data-split]").forEach(function (el) {
    if ("IntersectionObserver" in window) return;
    el.classList.add("seen");
  });
  setTimeout(function () {
    document.querySelectorAll(".hero [data-split]").forEach(function (el) { el.classList.add("seen"); });
  }, 700);
  var pj = [].slice.call(document.querySelectorAll(".pj"));
  var cur = 0;
  var hover = false;
  function setPj(i) {
    cur = i;
    pj.forEach(function (p, k) { p.classList.toggle("on", k === i); });
  }
  pj.forEach(function (p, i) {
    ["mouseenter", "focus", "click"].forEach(function (ev) {
      p.addEventListener(ev, function () { setPj(i); });
    });
  });
  var strip = document.querySelector(".proj");
  if (strip && MOTION) {
    strip.addEventListener("mouseenter", function () { hover = true; });
    strip.addEventListener("mouseleave", function () { hover = false; });
    setInterval(function () { if (!hover && innerWidth > 860) setPj((cur + 1) % pj.length); }, 4200);
  }
})();

/* v2 products filter, gallery zoom, quote note */
(function () {
  var MOTION = !matchMedia("(prefers-reduced-motion: reduce)").matches;
  var doc = document.documentElement;
  var alias = { monument: "monuments", arch: "architectural", figure: "religious" };

  var grid = document.getElementById("pgrid");
  if (grid) {
    var cards = [].slice.call(grid.querySelectorAll(".pc"));
    var chips = [].slice.call(document.querySelectorAll(".fbar .chip"));
    var shown = document.getElementById("shown");
    var made = document.getElementById("made");
    var madeFig = document.getElementById("made-fig");
    function writeCat(cat) {
      var p = new URLSearchParams(location.search);
      if (cat === "all") p.delete("cat");
      else p.set("cat", cat);
      var s = p.toString();
      try { history.replaceState(null, "", s ? "?" + s : location.pathname); } catch (e) {}
    }
    function setCat(cat, animate) {
      var first = {};
      if (animate && MOTION) {
        cards.forEach(function (c, i) {
          if (!c.hidden) first[i] = c.getBoundingClientRect();
        });
      }
      var n = 0;
      cards.forEach(function (c) {
        var on = cat === "all" || c.dataset.cat === cat;
        c.hidden = !on;
        c.style.display = on ? "" : "none";
        if (on) { n++; c.classList.add("seen"); }
      });
      if (made) {
        made.hidden = !(cat === "all" || cat === "architectural");
        if (!made.hidden) made.classList.add("seen");
      }
      if (madeFig) {
        var religiousOn = 0;
        cards.forEach(function (c) {
          if (!c.hidden && c.dataset.cat === "religious") religiousOn++;
        });
        madeFig.hidden = !(cat === "religious" && religiousOn === 0);
        if (!madeFig.hidden) madeFig.classList.add("seen");
      }
      chips.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.cat === cat ? "true" : "false"); });
      if (shown) shown.textContent = String(n);
      if (animate && MOTION) {
        var k = 0;
        cards.forEach(function (c, i) {
          if (c.hidden) return;
          var f = first[i];
          var l = c.getBoundingClientRect();
          if (f) {
            c.animate([{ transform: "translate(" + (f.left - l.left) + "px," + (f.top - l.top) + "px)" }, { transform: "none" }], { duration: 700, easing: "cubic-bezier(.2,.7,.1,1)" });
          } else {
            c.animate([{ opacity: 0, transform: "translateY(24px) scale(.96)" }, { opacity: 1, transform: "none" }], { duration: 650, delay: Math.min(k, 12) * 40, easing: "cubic-bezier(.2,.7,.1,1)", fill: "backwards" });
            k++;
          }
        });
        [made, madeFig].forEach(function (el) {
          if (el && !el.hidden) el.animate([{ opacity: 0, transform: "translateY(20px)" }, { opacity: 1, transform: "none" }], { duration: 650, easing: "cubic-bezier(.2,.7,.1,1)" });
        });
      }
    }
    chips.forEach(function (b) {
      b.addEventListener("click", function () {
        setCat(b.dataset.cat, true);
        writeCat(b.dataset.cat);
      });
    });
    var q = new URLSearchParams(location.search).get("cat");
    if (q && alias[q]) {
      q = alias[q];
      writeCat(q);
    }
    if (q && chips.some(function (b) { return b.dataset.cat === q; })) setCat(q, false);
  }

  var main = document.getElementById("mainph");
  if (main) {
    var sl = [].slice.call(main.querySelectorAll(".sl2"));
    var th = [].slice.call(document.querySelectorAll(".gal .thumb"));
    var gi = document.getElementById("gi");
    var gc = document.getElementById("gcap");
    var cur = 0;
    function capText(img) {
      return doc.lang === "zh" ? img.dataset.capZh : img.dataset.capEn;
    }
    function show(i) {
      if (!sl.length) return;
      cur = (i + sl.length) % sl.length;
      sl.forEach(function (s, k) { s.classList.toggle("on", k === cur); });
      th.forEach(function (t, k) {
        if (k === cur) t.setAttribute("aria-current", "true");
        else t.removeAttribute("aria-current");
      });
      if (gi) gi.textContent = String(cur + 1);
      var img = sl[cur].querySelector("img");
      if (gc && img) {
        gc.dataset.en = img.dataset.capEn || "";
        gc.dataset.zh = img.dataset.capZh || "";
        gc.textContent = capText(img);
      }
      main.classList.remove("zoom");
    }
    th.forEach(function (t, i) { t.addEventListener("click", function () { show(i); }); });
    main.addEventListener("click", function (e) {
      if (e.target.closest(".thumb")) return;
      main.classList.toggle("zoom");
    });
    main.addEventListener("mousemove", function (e) {
      var r = main.getBoundingClientRect();
      main.style.setProperty("--zx", ((e.clientX - r.left) / r.width * 100) + "%");
      main.style.setProperty("--zy", ((e.clientY - r.top) / r.height * 100) + "%");
    });
    main.addEventListener("mouseleave", function () { main.classList.remove("zoom"); });
    document.addEventListener("keydown", function (e) {
      if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
      if (e.key === "ArrowRight") show(cur + 1);
      if (e.key === "ArrowLeft") show(cur - 1);
      if (e.key === "Escape") main.classList.remove("zoom");
    });
    document.querySelectorAll(".lang button").forEach(function (b) {
      b.addEventListener("click", function () {
        setTimeout(function () {
          var img = sl[cur] && sl[cur].querySelector("img");
          if (gc && img) gc.textContent = (document.documentElement.lang === "zh" ? img.dataset.capZh : img.dataset.capEn);
        }, 260);
      });
    });
  }

  var form = document.getElementById("qm");
  if (!form) return;
  var wrap = document.getElementById("qmwrap");
  var thanks = document.getElementById("qthanks");
  var stamp = document.getElementById("stampbox");
  var file = document.getElementById("qfile");
  var list = document.getElementById("qthumbs");
  var rec = form.querySelector(".recess");
  var files = [];
  var params = new URLSearchParams(location.search);
  var catInput = document.getElementById("qcat");
  var itemInput = document.getElementById("qitem");
  if (catInput && params.get("category")) catInput.value = params.get("category");
  if (itemInput && params.get("item")) itemInput.value = params.get("item");
  var msg = document.getElementById("qmsg");
  if (params.get("item")) {
    form.dataset.prefillEn = "I would like a piece like: " + params.get("item");
    form.dataset.prefillZh = "我想做一件类似的：" + (params.get("item_zh") || params.get("item"));
    if (msg && !msg.value) msg.value = doc.lang === "zh" ? form.dataset.prefillZh : form.dataset.prefillEn;
  }
  document.querySelectorAll(".lang button").forEach(function (b) {
    b.addEventListener("click", function () {
      var next = b.dataset.l === "zh" ? form.dataset.prefillZh : form.dataset.prefillEn;
      if (!msg || !next) return;
      if (msg.value === form.dataset.prefillEn || msg.value === form.dataset.prefillZh) msg.value = next;
    });
  });
  function T(en, zh) { return document.documentElement.lang === "zh" ? zh : en; }
  function renderFiles() {
    list.innerHTML = "";
    files.forEach(function (f, i) {
      var li = document.createElement("li");
      var im = new Image();
      var b = document.createElement("button");
      im.src = f.url;
      im.alt = f.name;
      b.type = "button";
      b.textContent = "×";
      b.setAttribute("aria-label", T("Remove ", "移除 ") + f.name);
      b.addEventListener("click", function () {
        URL.revokeObjectURL(f.url);
        files.splice(i, 1);
        renderFiles();
      });
      li.appendChild(im);
      li.appendChild(b);
      list.appendChild(li);
    });
  }
  function addFiles(fl) {
    [].forEach.call(fl, function (f) {
      if (files.length < 3 && /^image\//.test(f.type)) files.push({ name: f.name, url: URL.createObjectURL(f), file: f });
    });
    renderFiles();
  }
  file.addEventListener("change", function () { addFiles(file.files); file.value = ""; });
  ["dragenter", "dragover"].forEach(function (ev) {
    rec.addEventListener(ev, function (e) { e.preventDefault(); rec.classList.add("over"); });
  });
  ["dragleave", "drop"].forEach(function (ev) {
    rec.addEventListener(ev, function (e) {
      e.preventDefault();
      rec.classList.remove("over");
      if (ev === "drop" && e.dataTransfer) addFiles(e.dataTransfer.files);
    });
  });
  form.addEventListener("input", function (e) {
    var f = e.target.closest(".ff");
    if (f && e.target.value.trim()) f.classList.remove("bad");
  });
  function showThanks(mode) {
    wrap.classList.add("done");
    thanks.hidden = false;
    stamp.classList.remove("go");
    void stamp.offsetWidth;
    if (MOTION) stamp.classList.add("go");
    var n = (form.elements.name.value || "").trim().replace(/[<>&]/g, "");
    var h = document.getElementById("qthx");
    h.dataset.en = n ? "Thank you, " + n + "." : "Thank you. Got it.";
    h.dataset.zh = n ? "谢谢您，" + n + "。" : "谢谢，已收到。";
    h.textContent = T(h.dataset.en, h.dataset.zh);
    var p = document.getElementById("qthx-p");
    var mail = form.getAttribute("data-mail") || "397816861@qq.com";
    if (mode === "sent") {
      p.dataset.en = "We have your note and will reply.";
      p.dataset.zh = "我们已收到留言，会回复您。";
    } else {
      p.dataset.en = "Your email app should open with this note. If it does not, write to " + mail + ".";
      p.dataset.zh = "邮件程序应会打开这封留言。如果没有，请写信至 " + mail + "。";
    }
    p.textContent = T(p.dataset.en, p.dataset.zh);
    if (!doc.classList.contains("shot")) thanks.scrollIntoView({ behavior: MOTION ? "smooth" : "auto", block: "center" });
  }
  function sendMail() {
    var data = new FormData(form);
    var lines = [];
    data.forEach(function (v, k) {
      if (k === "bot-field" || k === "form-name" || v instanceof File) return;
      if (String(v).trim()) lines.push(k + ": " + v);
    });
    if (files.length) lines.push("photos: " + files.map(function (f) { return f.name; }).join(", ") + " (attach these files in your email; this page cannot attach them)");
    var mail = form.getAttribute("data-mail") || "397816861@qq.com";
    var subject = document.documentElement.lang === "zh" ? "嘉阳雕塑询价" : "Jiayang sculpture quote";
    var href = "mailto:" + mail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
    form.dataset.mailto = href;
    window.location.href = href;
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bot = form.querySelector("[name=bot-field]");
    if (bot && bot.value) return;
    var first = null;
    form.querySelectorAll(".ff").forEach(function (f) {
      var i = f.querySelector("input,textarea");
      var ok = i && i.value.trim().length > 0;
      f.classList.toggle("bad", !ok);
      if (!ok && !first) first = i;
    });
    if (first) { first.focus(); return; }
    var endpoint = (form.getAttribute("data-endpoint") || "").trim();
    var remote = endpoint.indexOf("http") === 0 || endpoint === "netlify";
    if (!remote) {
      showThanks("mail");
      setTimeout(sendMail, 60);
      return;
    }
    var fd = new FormData(form);
    files.forEach(function (f) { fd.append("photos", f.file, f.name); });
    var url = endpoint === "netlify" ? "" : endpoint;
    var headers = endpoint === "netlify" ? {} : { Accept: "application/json" };
    fetch(url, { method: "POST", body: fd, headers: headers }).then(function (r) {
      if (!r.ok) throw new Error("status");
      showThanks("sent");
    }).catch(function () {
      showThanks("mail");
      setTimeout(sendMail, 60);
    });
  });
  document.getElementById("qagain").addEventListener("click", function () {
    form.reset();
    files.forEach(function (f) { URL.revokeObjectURL(f.url); });
    files = [];
    renderFiles();
    form.querySelectorAll(".ff").forEach(function (f) { f.classList.remove("bad"); });
    thanks.hidden = true;
    wrap.classList.remove("done");
    stamp.classList.remove("go");
    delete form.dataset.mailto;
    if (catInput && params.get("category")) catInput.value = params.get("category");
    if (itemInput && params.get("item")) itemInput.value = params.get("item");
    if (msg && form.dataset.prefillEn) msg.value = document.documentElement.lang === "zh" ? form.dataset.prefillZh : form.dataset.prefillEn;
    form.elements.name.focus();
  });
})();
