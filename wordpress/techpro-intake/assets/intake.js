/*!
 * Techpro Intake Assistant — website chat for law firms.
 * Collects intake details, flags emergencies, books consultations and never gives legal advice.
 * Config comes from window.TPIntakeConfig (set by the WordPress plugin or the demo page).
 */
(function () {
  "use strict";

  var C = window.TPIntakeConfig || {};
  var cfg = {
    firmName: C.firmName || "Our Law Firm",
    phone: C.phone || "",
    mode: C.mode === "live" ? "live" : "demo",
    restUrl: C.restUrl || "",
    nonce: C.nonce || "",
    bookingUrl: C.bookingUrl || "",
    officeHours: C.officeHours || "Monday–Friday, 9 AM–6 PM",
    accent: C.accent || "#1f4e8c",
    aiEnabled: !!C.aiEnabled,
    practiceAreas: Array.isArray(C.practiceAreas) && C.practiceAreas.length
      ? C.practiceAreas
      : ["Family immigration", "Work visa", "Green card", "Citizenship", "Something else"],
    faq: Array.isArray(C.faq) ? C.faq : [],
    autoOpen: !!C.autoOpen
  };

  var DISCLAIMER = "I’m a virtual intake assistant for " + cfg.firmName +
    ". I’m not a lawyer and can’t give legal advice, but I can collect your details and book a consultation with an attorney.";

  var URGENT = /(detain|detention|\bice\b|arrest|deport|removal|court (date )?(is )?(tomorrow|today|this week)|hearing (is )?(tomorrow|today|this week)|emergency)/i;

  var lead = { area: "", urgency: "", details: "", location: "", name: "", email: "", phone: "", textConsent: false, slot: "", transcript: [] };
  var step = "start";
  var el = {};

  // ---------- small DOM helpers ----------
  function h(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "class") n.className = attrs[k];
      else if (k === "text") n.textContent = attrs[k];
      else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }
  function scroll() { el.log.scrollTop = el.log.scrollHeight; }
  function say(text, who) {
    var row = h("div", { class: "tpi-msg tpi-" + (who || "bot") }, [h("div", { class: "tpi-bubble", text: text })]);
    el.log.appendChild(row);
    lead.transcript.push((who === "user" ? "Visitor: " : "Assistant: ") + text);
    scroll();
    return row;
  }
  function typing(ms, then) {
    var t = h("div", { class: "tpi-msg tpi-bot tpi-typing", "aria-hidden": "true" }, [h("div", { class: "tpi-bubble" }, [h("span"), h("span"), h("span")])]);
    el.log.appendChild(t); scroll();
    setTimeout(function () { t.remove(); then(); }, ms);
  }
  function bot(text, then) { typing(450 + Math.min(text.length * 8, 700), function () { say(text, "bot"); if (then) then(); }); }
  function chips(options, onPick) {
    clearChips();
    var wrap = h("div", { class: "tpi-chips", role: "group", "aria-label": "Choose an option" });
    options.forEach(function (o) {
      wrap.appendChild(h("button", { type: "button", class: "tpi-chip", text: o, onclick: function () { clearChips(); say(o, "user"); onPick(o); } }));
    });
    el.log.appendChild(wrap); scroll();
  }
  function clearChips() { Array.prototype.forEach.call(el.log.querySelectorAll(".tpi-chips"), function (c) { c.remove(); }); }
  function setPlaceholder(t) { el.input.placeholder = t; }

  // ---------- conversation flow ----------
  function start() {
    step = "area";
    bot("Hi! Thanks for contacting " + cfg.firmName + ".", function () {
      bot(DISCLAIMER, function () {
        bot("What can we help you with today?", function () { chips(cfg.practiceAreas, onArea); });
      });
    });
  }
  function onArea(v) {
    lead.area = v; step = "urgency";
    bot("Got it. Is there a deadline or anything urgent?", function () {
      chips(["Court date or deadline within 2 weeks", "Someone is detained / emergency", "No urgent deadline"], onUrgency);
    });
  }
  function onUrgency(v) {
    lead.urgency = v;
    if (/detained|emergency/i.test(v)) return urgent(function () { askDetails(); });
    askDetails();
  }
  function urgent(then) {
    var msg = "This sounds urgent. Please call us now" + (cfg.phone ? " at " + cfg.phone : "") +
      " so an attorney can review it as soon as possible. I’ll also mark your request as urgent.";
    lead.urgency = lead.urgency || "Marked urgent";
    if (lead.urgency.indexOf("URGENT") !== 0) lead.urgency = "URGENT — " + lead.urgency;
    bot(msg, then);
  }
  function askDetails() {
    step = "details"; setPlaceholder("Briefly describe your situation…");
    bot("In a sentence or two, what’s happening? Please don’t include passport or ID numbers here.");
  }
  function askLocation() {
    step = "location"; setPlaceholder("City and state (optional)");
    bot("Thanks. Which city and state are you in? (Type “skip” if you prefer.)");
  }
  function askName() { step = "name"; setPlaceholder("Your full name"); bot("What’s your name?"); }
  function askEmail() { step = "email"; setPlaceholder("you@example.com"); bot("Thanks, " + firstName() + ". What’s the best email for you?"); }
  function askPhone() { step = "phone"; setPlaceholder("Phone number (optional)"); bot("And a phone number? (Type “skip” if you prefer email only.)"); }
  function askConsent() {
    step = "consent";
    bot("May we text you about your consultation? Message and data rates may apply; reply STOP to opt out.", function () {
      chips(["Yes, you can text me", "No, email only"], function (v) { lead.textConsent = /^yes/i.test(v); offerBooking(); });
    });
  }
  function offerBooking() {
    step = "booking"; setPlaceholder("Ask a question…");
    if (cfg.mode === "live" && cfg.bookingUrl) {
      bot("Great! You can pick a time for your consultation here:", function () {
        var a = h("a", { class: "tpi-book", href: cfg.bookingUrl, target: "_blank", rel: "noopener", text: "Choose a consultation time ↗" });
        var row = h("div", { class: "tpi-msg tpi-bot" }, [a]); el.log.appendChild(row); scroll();
        submitLead("Booking link sent");
      });
      return;
    }
    bot("Great! Here are the next available consultation times:", function () {
      chips(demoSlots(), function (v) { lead.slot = v; submitLead(v); });
    });
  }
  function demoSlots() {
    var out = [], d = new Date(), times = ["10:00 AM", "2:00 PM", "4:30 PM"];
    while (out.length < 3) {
      d.setDate(d.getDate() + 1);
      var day = d.getDay(); if (day === 0 || day === 6) continue;
      out.push(d.toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" }) + " · " + times[out.length]);
    }
    return out;
  }
  function submitLead(slotText) {
    step = "done";
    var finish = function (ok) {
      bot(ok
        ? "You’re all set" + (lead.slot ? " for " + lead.slot : "") + ". We’ve sent your details to our team, and you’ll get a confirmation by email" + (lead.textConsent ? " and text" : "") + "."
        : "Thanks! I couldn’t send your details automatically. Please call us" + (cfg.phone ? " at " + cfg.phone : "") + " or email us, and mention this chat.",
        function () {
          if (cfg.mode === "demo") showSummary();
          bot("Anything else I can help with? You can type a question below.");
        });
    };
    if (cfg.mode !== "live" || !cfg.restUrl) return finish(true);
    fetch(cfg.restUrl + "lead", {
      method: "POST", credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-WP-Nonce": cfg.nonce },
      body: JSON.stringify(lead)
    }).then(function (r) { finish(r.ok); }).catch(function () { finish(false); });
  }
  function showSummary() {
    var rows = [
      ["Matter", lead.area], ["Urgency", lead.urgency], ["Details", lead.details], ["Location", lead.location || "—"],
      ["Name", lead.name], ["Email", lead.email], ["Phone", lead.phone || "—"], ["Texts OK", lead.textConsent ? "Yes" : "No"],
      ["Consultation", lead.slot || "Booking link sent"]
    ];
    var card = h("div", { class: "tpi-summary" }, [
      h("div", { class: "tpi-summary-title", text: "What the firm receives (demo view)" }),
      h("dl", null, [].concat.apply([], rows.map(function (r) { return [h("dt", { text: r[0] }), h("dd", { text: r[1] || "—" })]; })))
    ]);
    el.log.appendChild(h("div", { class: "tpi-msg tpi-bot" }, [card])); scroll();
  }
  function firstName() { return (lead.name || "").split(/\s+/)[0] || "there"; }

  // ---------- free text handling ----------
  function onUserText(text) {
    text = text.trim(); if (!text) return;
    say(text, "user");
    if (step === "consent") {
      if (/^(y|yes|ok|sure)/i.test(text)) { clearChips(); lead.textConsent = true; return offerBooking(); }
      if (/^(n|no)/i.test(text)) { clearChips(); lead.textConsent = false; return offerBooking(); }
    }
    if (step !== "booking" && step !== "consent") clearChips();
    if (URGENT.test(text)) {
      if (step === "done" || lead.urgency.indexOf("URGENT") === 0) {
        return bot("This sounds urgent. Please call us now" + (cfg.phone ? " at " + cfg.phone : "") + " so an attorney can review it as soon as possible.");
      }
      lead.urgency = lead.urgency || "Mentioned in chat";
      return urgent(function () { continueFlow(text); });
    }
    continueFlow(text);
  }
  function continueFlow(text) {
    var skip = /^skip$/i.test(text);
    switch (step) {
      case "area": lead.area = text; return onArea(text);
      case "urgency": return onUrgency(text);
      case "details": lead.details = text.slice(0, 1000); return askLocation();
      case "location": lead.location = skip ? "" : text.slice(0, 120); return askName();
      case "name": lead.name = text.slice(0, 120); return askEmail();
      case "email":
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) return bot("That email doesn’t look quite right. Could you check it?");
        lead.email = text.slice(0, 200); return askPhone();
      case "phone":
        if (skip) { lead.phone = ""; lead.textConsent = false; return offerBooking(); }
        if ((text.replace(/\D/g, "")).length < 10) return bot("Please enter a phone number with area code, or type “skip”.");
        lead.phone = text.slice(0, 40); return askConsent();
      default: return answerQuestion(text);
    }
  }
  function answerQuestion(q) {
    if (cfg.mode === "live" && cfg.aiEnabled && cfg.restUrl) {
      var row = say("…", "bot");
      fetch(cfg.restUrl + "ask", {
        method: "POST", credentials: "same-origin",
        headers: { "Content-Type": "application/json", "X-WP-Nonce": cfg.nonce },
        body: JSON.stringify({ question: q.slice(0, 600) })
      }).then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { row.querySelector(".tpi-bubble").textContent = (j && j.answer) || fallback(); scroll(); })
        .catch(function () { row.querySelector(".tpi-bubble").textContent = fallback(); });
      return;
    }
    bot(faqAnswer(q) || fallback());
  }
  function faqAnswer(q) {
    var s = q.toLowerCase();
    for (var i = 0; i < cfg.faq.length; i++) {
      var f = cfg.faq[i];
      if ((f.keywords || []).some(function (k) { return s.indexOf(k) !== -1; })) return f.answer;
    }
    return "";
  }
  function fallback() {
    return "That’s a good question for the attorney, and I can’t give legal advice. The fastest way to get an answer is a consultation" +
      (cfg.phone ? ", or call us at " + cfg.phone : "") + ".";
  }

  // ---------- widget shell ----------
  function build() {
    var root = h("div", { class: "tpi-root" });
    root.style.setProperty("--tpi-accent", cfg.accent);
    el.launcher = h("button", { type: "button", class: "tpi-launcher", "aria-expanded": "false", "aria-controls": "tpi-panel", text: "Chat with us" });
    el.log = h("div", { class: "tpi-log", role: "log", "aria-live": "polite", "aria-label": "Conversation" });
    el.input = h("input", { type: "text", class: "tpi-input", "aria-label": "Type your message", autocomplete: "off", maxlength: "1000", placeholder: "Type a message…" });
    var form = h("form", { class: "tpi-form", onsubmit: function (e) { e.preventDefault(); var v = el.input.value; el.input.value = ""; onUserText(v); } },
      [el.input, h("button", { type: "submit", class: "tpi-send", text: "Send" })]);
    el.panel = h("div", { id: "tpi-panel", class: "tpi-panel", role: "dialog", "aria-label": cfg.firmName + " chat", hidden: "" }, [
      h("div", { class: "tpi-head" }, [
        h("div", null, [h("div", { class: "tpi-title", text: cfg.firmName }), h("div", { class: "tpi-sub", text: "Virtual intake assistant · replies instantly" })]),
        h("button", { type: "button", class: "tpi-close", "aria-label": "Close chat", text: "×", onclick: close })
      ]),
      el.log, form,
      h("div", { class: "tpi-foot", text: "Not legal advice. Chatting does not create an attorney–client relationship." })
    ]);
    el.launcher.addEventListener("click", function () { el.panel.hidden ? open() : close(); });
    el.panel.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    root.appendChild(el.panel); root.appendChild(el.launcher);
    document.body.appendChild(root);
    if (cfg.autoOpen) setTimeout(open, 600);
  }
  function open() {
    el.panel.hidden = false; el.launcher.setAttribute("aria-expanded", "true"); el.launcher.textContent = "Close chat";
    if (step === "start") start();
    setTimeout(function () { el.input.focus(); }, 50);
  }
  function close() {
    el.panel.hidden = true; el.launcher.setAttribute("aria-expanded", "false"); el.launcher.textContent = "Chat with us"; el.launcher.focus();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
