// FR-013: presentation belongs to this browser, never to shared /settings.
(function () {
  "use strict";
  var root = document.documentElement;
  var toggle = document.getElementById("reading-mode-toggle");
  var page = document.querySelector(".requirement-reading-page");
  var key = "systems42-reading-mode";
  // Wiki IDs only: a standard such as ISO-25010 or a product code is content.
  var idPattern = /\b(?:GLO|GOAL|STK|CTX|EIF|DM|ACT|FR|QR|CON|BB|DR|ISS|SRC|UC|ADR|FEAT|US)(?:-[A-Z][A-Z0-9]*)*-\d+\b/g;

  function versions(original, label) {
    var full = document.createElement("span");
    full.className = "reading-full";
    original.replaceWith(full);
    full.appendChild(original);
    var plain = document.createElement("span");
    plain.className = "reading-plain";
    plain.textContent = label;
    full.after(plain);
  }

  if (page) {
    var body = page.querySelector(".detail-pane");
    var data = document.getElementById("reading-labels");
    var labels = data ? JSON.parse(data.textContent) : {};
    // Preserve the original DOM so switching back also restores every link.
    body.querySelectorAll(".wl[data-reading-label]").forEach(function (link) {
      if (!link.closest("pre, code, .mermaid")) versions(link, link.dataset.readingLabel);
    });
    var walker = document.createTreeWalker(body, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        return node.parentElement.closest(".reading-full, .reading-plain, pre, code, script, style, .mermaid, svg")
          ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) {
      var text = node.textContent;
      idPattern.lastIndex = 0;
      var matches = Array.from(text.matchAll(idPattern));
      if (!matches.length) return;
      var fragment = document.createDocumentFragment();
      var end = 0;
      matches.forEach(function (match) {
        fragment.appendChild(document.createTextNode(text.slice(end, match.index)));
        var full = document.createElement("span");
        full.className = "reading-full";
        full.textContent = match[0];
        var plain = document.createElement("span");
        plain.className = "reading-plain";
        plain.textContent = Object.prototype.hasOwnProperty.call(labels, match[0])
          ? labels[match[0]] : "Unresolved reference";
        fragment.appendChild(full);
        fragment.appendChild(plain);
        end = match.index + match[0].length;
      });
      fragment.appendChild(document.createTextNode(text.slice(end)));
      node.replaceWith(fragment);
    });
    // Hide the bookkeeping section, not Story or acceptance criteria. Mark
    // siblings only until the next section at the same or a higher level.
    body.querySelectorAll("h2, h3, h4, h5, h6").forEach(function (heading) {
      if (heading.textContent.trim().toLowerCase() !== "hierarchy") return;
      var level = Number(heading.tagName.slice(1));
      var node = heading;
      while (node) {
        node.classList.add("reading-metadata");
        node = node.nextElementSibling;
        if (node && /^H[1-6]$/.test(node.tagName) && Number(node.tagName.slice(1)) <= level) break;
      }
    });
  }

  function apply(on) {
    if (on) root.setAttribute("data-reading-mode", "on");
    else root.removeAttribute("data-reading-mode");
    if (toggle) toggle.setAttribute("aria-checked", String(on));
  }
  var on = root.getAttribute("data-reading-mode") === "on";
  apply(on);
  if (toggle) {
    toggle.hidden = false;
    toggle.addEventListener("click", function () {
      on = !on;
      apply(on);
      try { localStorage.setItem(key, on ? "on" : "off"); } catch (e) {}
    });
  }
  // Tabs of the same browser share a preference; other browsers never do.
  window.addEventListener("storage", function (event) {
    if (event.key === key || event.key === null) {
      on = event.key !== null && event.newValue === "on";
      apply(on);
    }
  });
})();
