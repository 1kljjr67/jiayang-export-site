/*! Jiayang AI chat widget */
(function () {
  "use strict";
  if (window.__jyAiChatMounted) return;
  window.__jyAiChatMounted = true;
  var CFG = Object.assign({ relayUrl: "", mail: "397816861@qq.com", phoneDisplay: "+86 18203128981", phoneTel: "+8618203128981" }, window.JY_AI_CHAT || {});
  var IC = {"x":"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M6 6l12 12M18 6L6 18\"/></svg>","send":"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M12 19V5M6 11l6-6 6 6\"/></svg>","arrow":"<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M5 12h14M13 6l6 6-6 6\"/></svg>","stone":"<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 17l3-9 6-4 7 4-1 9-7 3z\"/><path d=\"M7 8l5 4 8-4M12 12v8\"/></svg>","steps":"<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 6h10M4 12h16M4 18h7\"/></svg>","crate":"<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 7l9-4 9 4v10l-9 4-9-4z\"/><path d=\"M3 7l9 4 9-4M12 11v10\"/></svg>","quote":"<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M5 4h14v12H9l-4 4z\"/><path d=\"M9 9h6M9 12h4\"/></svg>","check":"<svg width=\"12\" height=\"12\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M5 12l4 4 10-10\"/></svg>"};
  var SEAL = "<span class=\"seal\" aria-hidden=\"true\"><b>嘉</b><b>阳</b></span>";
  var T = {"en":{"launch_b":"Ask Jiayang","launch_s":"Materials, custom, shipping","title":"Jiayang Assistant","status":"AI assistant · replies in your language","k":"Hello","h":"How can we help?","intro":"Ask about materials, custom orders, packing and shipping. For prices and timing, I will pass your request to our team.","lbl":"Try asking","chips":[{"id":"materials","icon":"stone","q":"What materials do you work with?"},{"id":"custom","icon":"steps","q":"How does a custom order work?"},{"id":"shipping","icon":"crate","q":"How do you pack and ship overseas?"},{"id":"quote","icon":"quote","q":"How do I get a quote?","pri":true}],"ph":"Type your question…","note":"AI assistant. Prices and lead times are confirmed by our team.","close":"Close","direct":"Or contact us directly","email":"Email","phone":"Phone","sendReq":"Send my request to the team","leaveDetails":"Leave my details","keepAsking":"Keep asking","leadTitle":"Leave your details","leadSub":"Just your name and one contact. Our team will reply with a quote.","nameLbl":"Your name","namePh":"Your name","contactLbl":"Email or phone","contactPh":"Email or phone number","reqLbl":"What would you like made?","filled":"Filled in from this chat","editHint":"You can edit this before sending.","sendTeam":"Send to the team","priv":"Your details are only used to reply to this request.","thanks":"Thank you. Got it.","thanksSub":"Your email app should open with this inquiry. If it does not, write to 397816861@qq.com.","sumName":"Name","sumContact":"Contact","sumReq":"Request","alsoReach":"You can also reach us directly","priceReply1":"I can't give prices or timing here. Each piece is quoted by our team once they have seen your reference, and the lead time is quoted together with the drawing.","priceReply2":"If you leave your name and an email or phone number, I will pass on what you told me, and the team will reply to you directly.","freeFallback":"I can't confirm this directly here. Please leave your name and one contact method, and our team will reply to you.","needContact":"Please enter an email or phone number.","needName":"Please enter your name.","mailSubject":"Jiayang sculpture inquiry (chat)","materialsAns":["We work in stone, stainless steel and fiberglass in the same workshop in Quyang.","Stone follows the Quyang carving tradition, cut to your drawing and size. Stainless steel and fiberglass are fabricated to the form you need. Material and size are confirmed with you before making starts."],"customAns":["Custom is how we work. Send a photograph, a sketch, a rough size and the place it will stand.","We draw the piece so you can check proportion and form. Material, size and the quote are agreed before making starts. Then it is carved or fabricated in Quyang, dry-fitted and numbered at the factory, confirmed with photo and video, then packed and shipped."],"shippingAns":["Export packing uses wooden crates or steel frames. Pieces are numbered to match the installation drawing. English installation drawings and a video are included; remote video guidance is available.","A ChAFTA certificate of origin is available on request; Australian import duty may qualify for 0%, depending on the goods and the importer's paperwork. Lead time is quoted with the drawing — we do not publish a fixed number of days."],"quoteAns":["Tell us what you have in mind — photos and rough sizes are enough to start. Our team quotes after seeing your reference; lead time is quoted together with the drawing.","I can't give a price here. Leave your name and an email or phone number, and I will pass on what you told me."]},"zh":{"launch_b":"咨询嘉阳","launch_s":"材质、定制、运输","title":"嘉阳 AI 助手","status":"AI 助手 · 用您的语言回复","k":"您好","h":"有什么可以帮您？","intro":"可以问我材质、定制流程、包装与运输。涉及价格和工期时，我会把您的需求转给我们的团队。","lbl":"可以这样问","chips":[{"id":"materials","icon":"stone","q":"你们使用哪些材质？"},{"id":"custom","icon":"steps","q":"定制流程是怎样的？"},{"id":"shipping","icon":"crate","q":"出口如何包装和运输？"},{"id":"quote","icon":"quote","q":"怎样获取报价？","pri":true}],"ph":"输入您的问题…","note":"AI 助手。价格与工期由我们的团队确认。","close":"关闭","direct":"也可以直接联系我们","email":"邮箱","phone":"电话","sendReq":"把我的需求发给团队","leaveDetails":"留下联系方式","keepAsking":"继续提问","leadTitle":"留下您的信息","leadSub":"只需姓名和一种联系方式。我们的团队会回复报价。","nameLbl":"您的姓名","namePh":"您的姓名","contactLbl":"邮箱或电话","contactPh":"邮箱或电话号码","reqLbl":"您想做什么？","filled":"已根据对话填写","editHint":"发送前可以修改。","sendTeam":"发给团队","priv":"您的信息仅用于回复本次询价。","thanks":"谢谢，已收到。","thanksSub":"邮件程序应会打开这封询价。如果没有，请写信至 397816861@qq.com。","sumName":"姓名","sumContact":"联系方式","sumReq":"需求","alsoReach":"也可以直接联系我们","priceReply1":"这里不能报具体价格或工期。每件作品都要团队看过参考后再报价，工期也随图纸一起确认。","priceReply2":"如果您留下姓名和邮箱或电话，我会把您说过的内容转给团队，由他们直接回复您。","freeFallback":"这个问题我无法在这里直接确认。请留下您的姓名和一种联系方式，我们的团队会回复您。","needContact":"请填写邮箱或电话。","needName":"请填写姓名。","mailSubject":"嘉阳雕塑询价（客服对话）","materialsAns":["我们在曲阳同一车间使用石材、不锈钢与玻璃钢。","石材沿用曲阳雕刻传统，按图纸与尺寸雕刻；不锈钢与玻璃钢按所需造型制作。开工前会与您确认材质和尺寸。"],"customAns":["定制是我们的常规做法。请提供照片、草图、大致尺寸和摆放位置。","我们先出图，供您核对比例与造型；材质、尺寸和报价确认后再开工。在曲阳雕刻或制作，厂内预拼编号，照片与视频确认后包装发运。"],"shippingAns":["出口包装为木箱或钢架，每件编号并与安装图对应。附英文安装图与视频，可远程视频指导。","可应要求提供中澳自贸协定原产地证；澳大利亚关税有可能适用 0%，视货品与进口方手续而定。工期随图纸报价，我们不公布固定天数。"],"quoteAns":["告诉我们您的想法即可，照片和大致尺寸就够开始。团队看过参考后再报价；工期随图纸一起确认。","这里不能报价格。请留下姓名和邮箱或电话，我会把您说过的内容转过去。"]}};
  function lang() {
    return document.documentElement.lang === "zh" ? "zh" : "en";
  }
  function t() { return T[lang()]; }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function relayConfigured() {
    var u = (CFG.relayUrl || "").trim();
    return !!(u && u.indexOf("TODO") === -1 && /^https?:\/\//i.test(u));
  }
  var state = { open: false, view: "greeting", messages: [], actions: null, draftRequest: "", lead: { name: "", contact: "", request: "" }, sent: null, busy: false };
  var rootLaunch = null;
  var rootChat = null;

  function buildLaunch() {
    var x = t();
    var btn = document.createElement("button");
    btn.className = "jy-launch";
    btn.type = "button";
    btn.setAttribute("aria-label", x.launch_b);
    btn.innerHTML = SEAL + "<span class=\"jy-t\"><b></b><small></small></span>";
    btn.querySelector(".jy-t b").textContent = x.launch_b;
    btn.querySelector(".jy-t small").textContent = x.launch_s;
    btn.addEventListener("click", function () { openChat(); });
    return btn;
  }

  function buildShell() {
    var wrap = document.createElement("div");
    wrap.className = "jy-chat";
    wrap.setAttribute("role", "dialog");
    wrap.setAttribute("aria-modal", "true");
    wrap.hidden = true;
    wrap.innerHTML =
      "<div class=\"jy-hd\">" + SEAL +
      "<div class=\"jy-tt\"><b data-jy=\"title\"></b><small><i class=\"jy-dot\"></i><span data-jy=\"status\"></span></small></div>" +
      "<button class=\"jy-x\" type=\"button\" aria-label=\"Close\">" + IC.x + "</button></div>" +
      "<div class=\"jy-bd\" data-jy=\"bd\"></div>" +
      "<div class=\"jy-cp\"><div class=\"jy-in\">" +
      "<input class=\"jy-input\" type=\"text\" autocomplete=\"off\" maxlength=\"2000\" />" +
      "<button class=\"jy-snd\" type=\"button\" aria-label=\"Send\">" + IC.send + "</button>" +
      "</div><p class=\"jy-note\" data-jy=\"note\"></p></div>";
    wrap.querySelector(".jy-x").addEventListener("click", closeChat);
    var input = wrap.querySelector(".jy-input");
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendUserText(input.value);
      }
    });
    wrap.querySelector(".jy-snd").addEventListener("click", function () {
      sendUserText(input.value);
    });
    input.classList.add("jy-ph-input");
    return wrap;
  }

  function applyChrome() {
    var x = t();
    if (rootLaunch) {
      rootLaunch.setAttribute("aria-label", x.launch_b);
      rootLaunch.querySelector(".jy-t b").textContent = x.launch_b;
      rootLaunch.querySelector(".jy-t small").textContent = x.launch_s;
    }
    if (!rootChat) return;
    rootChat.querySelector('[data-jy="title"]').textContent = x.title;
    rootChat.querySelector('[data-jy="status"]').textContent = x.status;
    rootChat.querySelector('[data-jy="note"]').textContent = x.note;
    rootChat.querySelector(".jy-x").setAttribute("aria-label", x.close);
    var input = rootChat.querySelector(".jy-input");
    input.setAttribute("placeholder", x.ph);
    input.setAttribute("aria-label", x.ph);
  }

  function openChat() {
    state.open = true;
    if (rootLaunch) rootLaunch.hidden = true;
    rootChat.hidden = false;
    render();
    setTimeout(function () {
      var input = rootChat.querySelector(".jy-input");
      if (input) input.focus();
    }, 50);
  }
  function closeChat() {
    state.open = false;
    rootChat.hidden = true;
    if (rootLaunch) rootLaunch.hidden = false;
  }

  function paras(arr) {
    return (Array.isArray(arr) ? arr : [arr]).map(function (p) {
      return "<p>" + esc(p) + "</p>";
    }).join("");
  }

  function renderGreeting(bd) {
    var x = t();
    var chips = x.chips.map(function (c) {
      return "<button class=\"jy-chip" + (c.pri ? " pri" : "") + "\" type=\"button\" data-chip=\"" + c.id + "\">" +
        "<span class=\"jy-ci\">" + IC[c.icon] + "</span><span class=\"jy-ct\">" + esc(c.q) + "</span>" +
        "<span class=\"jy-ca\">" + IC.arrow + "</span></button>";
    }).join("");
    bd.className = "jy-bd";
    bd.innerHTML =
      "<div class=\"jy-hello\"><p class=\"jy-k\">" + esc(x.k) + "</p><h2>" + esc(x.h) + "</h2><p>" + esc(x.intro) + "</p></div>" +
      "<div class=\"jy-sugg\"><span class=\"jy-lbl\">" + esc(x.lbl) + "</span>" + chips + "</div>" +
      "<div class=\"jy-direct\"><span class=\"jy-lbl\">" + esc(x.direct) + "</span><div class=\"jy-reach\">" +
      "<a href=\"mailto:" + esc(CFG.mail) + "\"><small>" + esc(x.email) + "</small><b>" + esc(CFG.mail) + "</b></a>" +
      "<a href=\"tel:" + esc(CFG.phoneTel) + "\"><small>" + esc(x.phone) + "</small><b>" + esc(CFG.phoneDisplay) + "</b></a>" +
      "</div></div>";
    bd.querySelectorAll("[data-chip]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-chip");
        var chip = x.chips.find(function (c) { return c.id === id; });
        if (chip) handleSuggested(chip);
      });
    });
  }

  function renderChat(bd) {
    var x = t();
    bd.className = "jy-bd end";
    var html = state.messages.map(function (m) {
      if (m.role === "user") {
        return "<div class=\"jy-row me\"><div class=\"jy-msg\">" + paras(m.text) + "</div></div>";
      }
      return "<div class=\"jy-row ai\"><span class=\"jy-av\" aria-hidden=\"true\">嘉</span><div class=\"jy-msg\">" + paras(m.text) + "</div></div>";
    }).join("");
    if (state.actions && state.actions.type === "handoff") {
      html += "<div class=\"jy-act\"><button class=\"jy-btn ink\" type=\"button\" data-act=\"lead\">" +
        SEAL + esc(x.sendReq) + "</button></div>";
    }
    if (state.actions && state.actions.type === "price") {
      html += "<div class=\"jy-act\">" +
        "<button class=\"jy-btn ink\" type=\"button\" data-act=\"lead\">" + esc(x.leaveDetails) + "</button>" +
        "<button class=\"jy-btn line\" type=\"button\" data-act=\"keep\">" + esc(x.keepAsking) + "</button></div>";
    }
    bd.innerHTML = html;
    bd.querySelectorAll("[data-act]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var a = btn.getAttribute("data-act");
        if (a === "lead") showLead();
        if (a === "keep") { state.actions = null; render(); rootChat.querySelector(".jy-input").focus(); }
      });
    });
    bd.scrollTop = bd.scrollHeight;
  }

  function renderLead(bd) {
    var x = t();
    bd.className = "jy-bd end";
    var req = state.lead.request || state.draftRequest || "";
    var lastAi = "";
    for (var i = state.messages.length - 1; i >= 0; i--) {
      if (state.messages[i].role === "assistant") {
        lastAi = Array.isArray(state.messages[i].text) ? state.messages[i].text.join("\n") : state.messages[i].text;
        break;
      }
    }
    var showPriceCtx = /price|timing|报价|工期|cost|how long|多少钱/i.test(lastAi) || (state.actions && state.actions.type === "price");
    var top = "";
    if (showPriceCtx) {
      top = "<div class=\"jy-row ai\"><span class=\"jy-av\" aria-hidden=\"true\">嘉</span><div class=\"jy-msg\">" +
        paras([x.priceReply1, x.priceReply2]) + "</div></div>";
    }
    bd.innerHTML = top +
      "<div class=\"jy-lead\"><h3>" + esc(x.leadTitle) + "</h3>" +
      "<p class=\"jy-sub\">" + esc(x.leadSub) + "</p>" +
      "<div class=\"jy-f\"><label for=\"jy-name\">" + esc(x.nameLbl) + "</label>" +
      "<input id=\"jy-name\" class=\"jy-v\" type=\"text\" autocomplete=\"name\" placeholder=\"" + esc(x.namePh) + "\" /></div>" +
      "<div class=\"jy-f\"><label for=\"jy-contact\">" + esc(x.contactLbl) + " <span style=\"color:var(--vermilion-deep)\">*</span></label>" +
      "<input id=\"jy-contact\" class=\"jy-v\" type=\"text\" autocomplete=\"email\" placeholder=\"" + esc(x.contactPh) + "\" /></div>" +
      "<div class=\"jy-f\"><label for=\"jy-req\">" + esc(x.reqLbl) +
      " <span class=\"jy-auto\">" + IC.check + " " + esc(x.filled) + "</span></label>" +
      "<textarea id=\"jy-req\" class=\"jy-v multi\" rows=\"3\"></textarea>" +
      "<span class=\"jy-hint\">" + esc(x.editHint) + "</span></div>" +
      "<button class=\"jy-sendbtn\" type=\"button\">" + esc(x.sendTeam) + "</button>" +
      "<p class=\"jy-priv\">" + esc(x.priv) + "</p></div>";
    var nameEl = bd.querySelector("#jy-name");
    var contactEl = bd.querySelector("#jy-contact");
    var reqEl = bd.querySelector("#jy-req");
    nameEl.value = state.lead.name || "";
    contactEl.value = state.lead.contact || "";
    reqEl.value = req;
    [nameEl, contactEl, reqEl].forEach(function (el) {
      el.style.width = "100%";
      el.style.border = "0";
      el.style.outline = "none";
      el.style.background = "transparent";
      el.style.resize = el.tagName === "TEXTAREA" ? "vertical" : "none";
      el.style.font = "400 15px/1.4 var(--f-sans)";
      el.style.color = "var(--ink)";
      el.style.boxShadow = "0 1px 0 var(--line-stone)";
      el.style.padding = "6px 1px 7px";
      el.style.minHeight = el.tagName === "TEXTAREA" ? "52px" : "34px";
    });
    bd.querySelector(".jy-sendbtn").addEventListener("click", function () {
      submitLead(nameEl.value, contactEl.value, reqEl.value);
    });
    bd.scrollTop = bd.scrollHeight;
  }

  function renderSent(bd) {
    var x = t();
    var s = state.sent || {};
    bd.className = "jy-bd end";
    var prev = "";
    for (var i = state.messages.length - 1; i >= 0; i--) {
      if (state.messages[i].role === "assistant") {
        prev = "<div class=\"jy-row ai\"><span class=\"jy-av\" aria-hidden=\"true\">嘉</span><div class=\"jy-msg\">" + paras(state.messages[i].text) + "</div></div>";
        break;
      }
    }
    bd.innerHTML = prev +
      "<div class=\"jy-sent\">" + SEAL +
      "<h3>" + esc(x.thanks) + "</h3><p>" + esc(x.thanksSub) + "</p>" +
      "<div class=\"jy-sum\">" +
      "<div><span class=\"jy-k\">" + esc(x.sumName) + "</span><span>" + esc(s.name) + "</span></div>" +
      "<div><span class=\"jy-k\">" + esc(x.sumContact) + "</span><span>" + esc(s.contact) + "</span></div>" +
      "<div><span class=\"jy-k\">" + esc(x.sumReq) + "</span><span>" + esc(s.request) + "</span></div>" +
      "</div>" +
      "<p class=\"jy-or\">" + esc(x.alsoReach) + "</p>" +
      "<div class=\"jy-reach\">" +
      "<a href=\"mailto:" + esc(CFG.mail) + "\"><small>" + esc(x.email) + "</small><b>" + esc(CFG.mail) + "</b></a>" +
      "<a href=\"tel:" + esc(CFG.phoneTel) + "\"><small>" + esc(x.phone) + "</small><b>" + esc(CFG.phoneDisplay) + "</b></a>" +
      "</div></div>";
  }

  function render() {
    applyChrome();
    var bd = rootChat.querySelector('[data-jy="bd"]');
    if (state.view === "greeting") renderGreeting(bd);
    else if (state.view === "lead") renderLead(bd);
    else if (state.view === "sent") renderSent(bd);
    else renderChat(bd);
  }

  function pushUser(text) {
    state.messages.push({ role: "user", text: text });
    appendDraft(text);
  }
  function pushAssistant(texts, actions) {
    state.messages.push({ role: "assistant", text: texts });
    state.actions = actions || null;
  }
  function appendDraft(text) {
    if (!text) return;
    if (state.draftRequest) state.draftRequest += " ";
    state.draftRequest += text.replace(/\s+/g, " ").trim();
    if (state.draftRequest.length > 600) state.draftRequest = state.draftRequest.slice(0, 600);
  }

  function isPriceQuestion(text) {
    var s = text.toLowerCase();
    return /price|pricing|cost|quote|how much|budget|lead\s*time|how long|工期|报价|多少钱|费用|价钱|价格|几天|多久|周期/.test(s);
  }

  function matchFaq(text) {
    var s = text.toLowerCase();
    if (/material|stone|marble|stainless|fiberglass|glass\s*fiber|材质|石材|大理石|不锈钢|玻璃钢/.test(s) && !isPriceQuestion(text))
      return "materials";
    if (/custom|order process|how does|reference|定制|流程|怎么定|如何定/.test(s) && !isPriceQuestion(text))
      return "custom";
    if (/pack|ship|shipping|freight|crate|overseas|海运|包装|运输|出口|安装/.test(s) && !isPriceQuestion(text))
      return "shipping";
    if (/quote|询价|获取报价|get a quote|how do i get/.test(s))
      return "quote";
    return null;
  }

  function faqAnswer(id) {
    var x = t();
    if (id === "materials") return x.materialsAns;
    if (id === "custom") return x.customAns;
    if (id === "shipping") return x.shippingAns;
    if (id === "quote") return x.quoteAns;
    return [x.freeFallback];
  }

  function handleSuggested(chip) {
    state.view = "chat";
    pushUser(chip.q);
    if (chip.id === "quote") {
      pushAssistant(faqAnswer("quote"), { type: "price" });
    } else {
      pushAssistant(faqAnswer(chip.id), chip.id === "custom" ? { type: "handoff" } : null);
    }
    render();
  }

  function showLead() {
    state.view = "lead";
    state.lead.request = state.lead.request || state.draftRequest || "";
    render();
    setTimeout(function () {
      var n = rootChat.querySelector("#jy-name");
      if (n) n.focus();
    }, 30);
  }

  async function sendUserText(raw) {
    var text = (raw || "").trim();
    if (!text || state.busy) return;
    var input = rootChat.querySelector(".jy-input");
    if (input) input.value = "";
    state.view = "chat";
    pushUser(text);

    if (isPriceQuestion(text)) {
      var x = t();
      pushAssistant([x.priceReply1, x.priceReply2], { type: "price" });
      render();
      return;
    }

    if (relayConfigured()) {
      state.busy = true;
      render();
      try {
        var reply = await callRelay(text);
        if (reply && reply.kind === "price") {
          pushAssistant(reply.texts, { type: "price" });
        } else if (reply && reply.kind === "handoff") {
          pushAssistant(reply.texts, { type: "handoff" });
        } else if (reply && reply.texts) {
          pushAssistant(reply.texts, null);
        } else {
          pushAssistant([t().freeFallback], { type: "price" });
        }
      } catch (err) {
        pushAssistant([t().freeFallback], { type: "price" });
      }
      state.busy = false;
      render();
      return;
    }

    var faq = matchFaq(text);
    if (faq) {
      pushAssistant(faqAnswer(faq), faq === "quote" ? { type: "price" } : (faq === "custom" ? { type: "handoff" } : null));
    } else {
      pushAssistant([t().freeFallback], { type: "price" });
    }
    render();
  }

  async function callRelay(text) {
    var payload = {
      lang: lang(),
      message: text,
      history: state.messages.slice(0, -1).map(function (m) {
        return { role: m.role, content: Array.isArray(m.text) ? m.text.join("\n") : m.text };
      })
    };
    var res = await fetch(CFG.relayUrl.replace(/\/$/, "") + "/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(payload)
    });
    if (!res.ok) throw new Error("relay " + res.status);
    var data = await res.json();
    var texts = data.reply || data.texts || data.message;
    if (typeof texts === "string") texts = [texts];
    return { texts: texts, kind: data.kind || null };
  }

  function submitLead(name, contact, request) {
    var x = t();
    name = (name || "").trim();
    contact = (contact || "").trim();
    request = (request || "").trim();
    if (!name) { alert(x.needName); return; }
    if (!contact) { alert(x.needContact); return; }
    state.lead = { name: name, contact: contact, request: request };

    var lines = [
      "Name: " + name,
      "Contact: " + contact,
      "Request: " + request,
      "",
      "Source: AI chat widget",
      "Page: " + location.href
    ];
    var href = "mailto:" + CFG.mail +
      "?subject=" + encodeURIComponent(x.mailSubject) +
      "&body=" + encodeURIComponent(lines.join("\n"));

    if (relayConfigured()) {
      fetch(CFG.relayUrl.replace(/\/$/, "") + "/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: name, contact: contact, request: request, lang: lang(), page: location.href })
      }).catch(function () {});
    }

    var a = document.createElement("a");
    a.href = href;
    a.rel = "noopener";
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.__jyLastMailto = href;

    state.sent = { name: name, contact: contact, request: request };
    state.view = "sent";
    state.actions = null;
    render();
  }

  function onLangChange() {
    applyChrome();
    if (state.open) render();
  }


  /* Quote page only: the fixed closed capsule cannot avoid the contact cards and form at every
     scroll position on narrow screens (cards span the full width and the gaps are smaller than the
     capsule). So on quote.html the closed capsule is anchored to the page instead: it sits in the
     empty header band just above the contact cards (right-aligned, same as the design) and scrolls
     away with the page, so it never covers the phone/email/WhatsApp/WeChat cards or the form. */
  function isQuotePage() { return /quote\.html$/i.test(location.pathname); }
  var avoidQueued = false;
  var quoteAnchorTop = null;
  function anchorQuoteLaunch() {
    if (!isQuotePage() || !rootLaunch) return;
    var y0 = window.pageYOffset || document.documentElement.scrollTop || 0;
    rootLaunch.style.position = ""; rootLaunch.style.top = ""; rootLaunch.style.bottom = "";
    if (rootLaunch.hidden) { if (quoteAnchorTop !== null) { rootLaunch.style.position = "absolute"; rootLaunch.style.bottom = "auto"; rootLaunch.style.top = quoteAnchorTop + "px"; rootLaunch.style.zIndex = "45"; } return; }
    window.scrollTo({ top: 0, left: 0, behavior: "instant" });
    var D = rootLaunch.getBoundingClientRect();
    var h = D.height, gap = 10;
    var nav = document.querySelector(".nav");
    var minTop = (nav ? Math.max(0, nav.getBoundingClientRect().bottom) : 0) + 8;
    var sy = window.pageYOffset || 0;
    var blocks = [];
    document.querySelectorAll(".qc-grid .cc, .qm-cols, footer").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (!r.width || !r.height) return;
      if (r.right <= D.left || r.left >= D.right) return;
      blocks.push([r.top + sy - gap, r.bottom + sy + gap]);
    });
    function free(t) {
      if (t < minTop) return false;
      for (var i = 0; i < blocks.length; i++) if (!(t + h <= blocks[i][0] || t >= blocks[i][1])) return false;
      return true;
    }
    var best = null, def = Math.round(D.top + sy);
    for (var t = def; t >= minTop; t -= 2) { if (free(t)) { best = t; break; } }
    if (best === null) {
      var limit = document.documentElement.scrollHeight - h;
      for (var u = def; u <= limit; u += 2) { if (free(u)) { best = u; break; } }
    }
    if (best === null) best = minTop;
    rootLaunch.style.position = "absolute";
    rootLaunch.style.bottom = "auto";
    rootLaunch.style.top = best + "px";
    quoteAnchorTop = best;
    rootLaunch.style.zIndex = "45"; /* slide under the fixed nav (z 50) when scrolled past */
    window.scrollTo({ top: y0, left: 0, behavior: "instant" });
  }
  function queueAvoid() {
    if (avoidQueued) return;
    avoidQueued = true;
    requestAnimationFrame(function () { avoidQueued = false; anchorQuoteLaunch(); });
  }

  function mount() {
    Object.assign(CFG, window.JY_AI_CHAT || {});
    rootLaunch = buildLaunch();
    rootChat = buildShell();
    var style = document.createElement("style");
    style.textContent =
      ".jy-in{position:relative}" +
      ".jy-in .jy-input,.jy-in .jy-ph-input{flex:1;min-width:0;height:38px;border:0;outline:none;background:transparent;" +
      "font:400 14.5px/1 var(--f-sans);color:var(--ink);padding:0 8px}" +
      ".jy-in .jy-input::placeholder{color:var(--ink-3)}";
    document.head.appendChild(style);
    document.body.appendChild(rootLaunch);
    document.body.appendChild(rootChat);
    applyChrome();
    document.querySelectorAll(".lang button").forEach(function (b) {
      b.addEventListener("click", function () { setTimeout(onLangChange, 0); });
    });
    window.addEventListener("storage", function (e) {
      if (e.key === "jy-lang") onLangChange();
    });
    if (isQuotePage()) {
      window.addEventListener("resize", queueAvoid);
      window.addEventListener("load", queueAvoid);
      document.querySelectorAll(".lang button").forEach(function (b) { b.addEventListener("click", function () { setTimeout(queueAvoid, 0); }); });
      if (rootLaunch) new MutationObserver(queueAvoid).observe(rootLaunch, { attributes: true, attributeFilter: ["hidden"] });
      anchorQuoteLaunch();
      setTimeout(anchorQuoteLaunch, 400);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
  else mount();

})();
