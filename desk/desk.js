/*!
 * Techpro Front Desk — website chat for heating, cooling and plumbing companies.
 * Takes service requests 24/7, flags emergencies, gives only basic safety steps (never repair advice)
 * and books a visit. Config comes from window.TPDeskConfig. Styles: intake.css (tpi- classes).
 */
(function () {
  "use strict";

  // Live install: <script src="https://techpromindus.com/desk/desk.js" data-client="CLIENT_ID" async></script>
  // Settings come from the server; jobs are posted back to it. Demo pages set window.TPDeskConfig instead.
  var me = document.currentScript;
  var clientId = me && me.getAttribute("data-client");
  var cfg, callUs;

  function setup(C) {
    cfg = {
      company: C.company || "Our Heating & Cooling",
      phone: C.phone || "",
      city: C.city || "",
      mode: C.mode === "live" ? "live" : "demo",
      endpoint: C.endpoint || "",
      accent: C.accent || "#c2410c",
      services: Array.isArray(C.services) && C.services.length ? C.services
        : ["No heat", "No cooling / AC", "Water heater", "Leak or plumbing", "Tune-up / maintenance", "New system quote", "Something else"],
      faq: Array.isArray(C.faq) ? C.faq : [],
      autoOpen: !!C.autoOpen
    };
    callUs = cfg.phone ? " at " + cfg.phone : "";
  }

  var GAS = /(gas smell|smell (of )?gas|smells like gas|gas leak|rotten egg)/i;
  var CO = /(carbon monoxide|\bco alarm|\bco detector|co2? alarm going)/i;
  var FLOOD = /(burst|flood|flooding|water everywhere|pipe (broke|burst)|ceiling leak)/i;
  var URGENT = /(no heat|freezing|elderly|baby|infant|newborn|medical|oxygen|no water|sewage|backing up|emergency|tonight|right now|asap)/i;

  var job = { id: newId(), client: clientId || "", problem: "", urgency: "", details: "", address: "", name: "", phone: "", email: "", textConsent: false, slot: "", transcript: [] };
  var step = "start";
  function newId() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, function (c) {
      var r = Math.random() * 16 | 0; return (c === "x" ? r : (r & 3 | 8)).toString(16);
    });
  }
  var el = {};

  // ---------- DOM helpers ----------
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
    job.transcript.push((who === "user" ? "Customer: " : "Assistant: ") + text);
    scroll();
    return row;
  }
  function typing(ms, then) {
    var t = h("div", { class: "tpi-msg tpi-bot tpi-typing", "aria-hidden": "true" }, [h("div", { class: "tpi-bubble" }, [h("span"), h("span"), h("span")])]);
    el.log.appendChild(t); scroll();
    setTimeout(function () { t.remove(); then(); }, ms);
  }
  function bot(text, then) { typing(400 + Math.min(text.length * 7, 650), function () { say(text, "bot"); if (then) then(); }); }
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
  function markUrgent(reason) { if (job.urgency.indexOf("URGENT") !== 0) job.urgency = "URGENT — " + reason; }

  // ---------- safety ----------
  // Returns true when a safety message was shown. Only basic "get safe, call for help" steps; never repair advice.
  function safety(text, then) {
    if (GAS.test(text)) {
      markUrgent("possible gas leak");
      bot("Safety first: if you smell gas, leave the building now. Don’t flip light switches, use flames or start a car nearby. " +
        "From outside, call your gas company’s emergency line or 911.", function () {
          bot("Once everyone is safe, I can book a technician" + (cfg.phone ? ", or call us" + callUs : "") + ".", then);
        });
      return true;
    }
    if (CO.test(text)) {
      markUrgent("carbon monoxide alarm");
      bot("If a carbon monoxide alarm is going off, get everyone (and pets) outside to fresh air now and call 911. Don’t go back in until responders say it’s safe.", then);
      return true;
    }
    if (FLOOD.test(text)) {
      markUrgent("active water leak");
      bot("If you can do it safely, turn off your main water shut-off valve. Stay away from water near outlets or electrical panels. " +
        "I’m marking this urgent" + (cfg.phone ? " — for the fastest help call us" + callUs : "") + ".", then);
      return true;
    }
    return false;
  }

  // ---------- conversation ----------
  function start() {
    step = "problem";
    bot("Hi! Thanks for contacting " + cfg.company + ". I’m the virtual assistant. I can book a visit any time, day or night.", function () {
      bot("What’s going on?", function () { chips(cfg.services, onProblem); });
    });
  }
  function onProblem(v) {
    job.problem = v; step = "urgency";
    bot("Got it. How soon do you need help?", function () {
      chips(["Emergency — today", "In the next day or two", "This week is fine", "I smell gas"], onUrgency);
    });
  }
  function onUrgency(v) {
    if (/gas/i.test(v)) return safety("smell gas", askDetails);
    job.urgency = job.urgency || v;
    if (/emergency/i.test(v)) {
      markUrgent("customer needs help today");
      return bot("I’ll mark this urgent so the team sees it first" + (cfg.phone ? ". If it can’t wait, you can also call" + callUs : "") + ".", askDetails);
    }
    askDetails();
  }
  function askDetails() {
    step = "details"; setPlaceholder("e.g. furnace runs but blows cold air…");
    bot("Tell me a little more. What’s happening, and do you know the make or age of the system?");
  }
  function askAddress() {
    step = "address"; setPlaceholder("Street address or ZIP code");
    bot("What’s the service address (or at least the ZIP code)?");
  }
  function askName() { step = "name"; setPlaceholder("Your name"); bot("Thanks. What’s your name?"); }
  function askPhone() { step = "phone"; setPlaceholder("Mobile number"); bot("And the best phone number for the technician to reach you?"); }
  function askConsent() {
    step = "consent";
    bot("Can we text you appointment updates and the technician’s arrival time? Msg & data rates may apply; reply STOP to opt out.", function () {
      chips(["Yes, text me", "No, call only"], function (v) { job.textConsent = /^yes/i.test(v); askEmail(); });
    });
  }
  function askEmail() { step = "email"; setPlaceholder("Email (or type “skip”)"); bot("Email for your confirmation? (Type “skip” if you prefer.)"); }
  function offerSlots() {
    step = "booking"; setPlaceholder("Ask a question…");
    var urgentJob = job.urgency.indexOf("URGENT") === 0;
    bot(urgentJob ? "Here’s the first available emergency window:" : "Here are the next available arrival windows:", function () {
      chips(slots(urgentJob), function (v) { job.slot = v; submit(); });
    });
  }
  function slots(urgentJob) {
    if (urgentJob) return ["First available today (we’ll text an arrival time)", "Tomorrow 8–10 AM"];
    var out = [], d = new Date(), wins = ["8–10 AM", "12–2 PM", "3–5 PM"];
    while (out.length < 3) {
      d.setDate(d.getDate() + 1);
      if (d.getDay() === 0) continue;
      out.push(d.toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" }) + " · " + wins[out.length]);
    }
    return out;
  }
  function submit() {
    step = "done";
    var finish = function (ok) {
      bot(ok
        ? "Thanks, " + (job.name || "you’re all set") + ". Your request" + (job.slot ? " for " + job.slot : "") + " is in, and " + cfg.company +
          " will confirm the arrival window" + (job.textConsent ? " by text" : " by phone") + "."
        : "Sorry, I couldn’t send that automatically. Please call us" + callUs + " and mention this chat.",
        function () {
          if (cfg.mode === "demo") showSummary();
          bot("Anything else? You can ask about service areas, hours or pricing below.");
        });
    };
    if (cfg.mode !== "live" || !cfg.endpoint) return finish(true);
    fetch(cfg.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(job) })
      .then(function (r) { finish(r.ok); }).catch(function () { finish(false); });
  }
  function showSummary() {
    var rows = [
      ["Job", job.problem], ["Urgency", job.urgency || "Normal"], ["Details", job.details], ["Address", job.address],
      ["Name", job.name], ["Phone", job.phone], ["Texts OK", job.textConsent ? "Yes" : "No"], ["Email", job.email || "—"], ["Booked", job.slot]
    ];
    var card = h("div", { class: "tpi-summary" }, [
      h("div", { class: "tpi-summary-title", text: "What " + cfg.company + " receives instantly (demo view)" }),
      h("dl", null, [].concat.apply([], rows.map(function (r) { return [h("dt", { text: r[0] }), h("dd", { text: r[1] || "—" })]; })))
    ]);
    el.log.appendChild(h("div", { class: "tpi-msg tpi-bot" }, [card])); scroll();
  }

  // ---------- free text ----------
  function onUserText(text) {
    text = text.trim(); if (!text) return;
    say(text, "user");
    if (step === "consent") {
      if (/^(y|yes|ok|sure)/i.test(text)) { clearChips(); job.textConsent = true; return askEmail(); }
      if (/^(n|no)/i.test(text)) { clearChips(); job.textConsent = false; return askEmail(); }
    }
    if (step !== "booking" && step !== "consent") clearChips();
    if (safety(text, function () { continueFlow(text); })) return;
    if (URGENT.test(text) && step !== "done" && step !== "booking") markUrgent("mentioned in chat");
    continueFlow(text);
  }
  function continueFlow(text) {
    var skip = /^skip$/i.test(text);
    switch (step) {
      case "problem": return onProblem(text);
      case "urgency": return onUrgency(text);
      case "details": job.details = text.slice(0, 1000); return askAddress();
      case "address":
        if (text.length < 5) return bot("Could you add the street or ZIP code so we know where to send the technician?");
        job.address = text.slice(0, 200); return askName();
      case "name": job.name = text.slice(0, 120); return askPhone();
      case "phone":
        if (text.replace(/\D/g, "").length < 10) return bot("Please enter a phone number with area code.");
        job.phone = text.slice(0, 40); return askConsent();
      case "email":
        if (!skip && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) return bot("That email doesn’t look right. Check it, or type “skip”.");
        job.email = skip ? "" : text.slice(0, 200); return offerSlots();
      default: return bot(faqAnswer(text) || fallback());
    }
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
    return "Good question — a technician can answer that on the visit" + (cfg.phone ? ", or call us" + callUs : "") + ". I can’t give repair advice in chat, but I can book you in.";
  }

  // ---------- widget shell ----------
  function build() {
    var root = h("div", { class: "tpi-root" });
    root.style.setProperty("--tpi-accent", cfg.accent);
    el.launcher = h("button", { type: "button", class: "tpi-launcher", "aria-expanded": "false", "aria-controls": "tpi-panel", text: "Book service" });
    el.log = h("div", { class: "tpi-log", role: "log", "aria-live": "polite", "aria-label": "Conversation" });
    el.input = h("input", { type: "text", class: "tpi-input", "aria-label": "Type your message", autocomplete: "off", maxlength: "1000", placeholder: "Type a message…" });
    var form = h("form", { class: "tpi-form", onsubmit: function (e) { e.preventDefault(); var v = el.input.value; el.input.value = ""; onUserText(v); } },
      [el.input, h("button", { type: "submit", class: "tpi-send", text: "Send" })]);
    el.panel = h("div", { id: "tpi-panel", class: "tpi-panel", role: "dialog", "aria-label": cfg.company + " chat", hidden: "" }, [
      h("div", { class: "tpi-head" }, [
        h("div", null, [h("div", { class: "tpi-title", text: cfg.company }), h("div", { class: "tpi-sub", text: "Virtual assistant · books visits 24/7" })]),
        h("button", { type: "button", class: "tpi-close", "aria-label": "Close chat", text: "×", onclick: close })
      ]),
      el.log, form,
      h("div", { class: "tpi-foot", text: "Virtual assistant, not a technician. In an emergency call 911." })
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
    el.panel.hidden = true; el.launcher.setAttribute("aria-expanded", "false"); el.launcher.textContent = "Book service"; el.launcher.focus();
  }

  function ready(fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); }

  if (clientId && /^[a-z0-9-]{3,40}$/.test(clientId)) {
    var origin = new URL(me.src).origin;
    var css = document.createElement("link");
    css.rel = "stylesheet"; css.href = origin + "/desk/desk.css";
    document.head.appendChild(css);
    fetch(origin + "/api/desk/config?c=" + encodeURIComponent(clientId))
      .then(function (r) { if (!r.ok) throw new Error("config " + r.status); return r.json(); })
      .then(function (C) {
        C.mode = "live";
        C.endpoint = origin + "/api/desk/job?c=" + encodeURIComponent(clientId);
        setup(C); ready(build);
      })
      .catch(function () { /* stay hidden rather than show a broken widget */ });
  } else {
    setup(window.TPDeskConfig || {}); ready(build);
  }
})();
