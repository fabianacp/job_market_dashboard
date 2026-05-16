(function () {
  var alreadyObserved = new WeakSet();

  function sendStart(iframe) {
    try {
      iframe.contentWindow.postMessage('start', '*');
    } catch (e) {}
  }

  function observeIframe(iframe) {
    if (alreadyObserved.has(iframe)) return;
    alreadyObserved.add(iframe);

    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          io.unobserve(entry.target);
          var el = entry.target;
          // If iframe hasn't finished loading yet, wait for it then send
          if (!el.contentDocument || el.contentDocument.readyState !== 'complete') {
            el.addEventListener('load', function () { sendStart(el); }, { once: true });
          } else {
            sendStart(el);
          }
        });
      },
      { threshold: 0.05 }
    );

    io.observe(iframe);
  }

  function scanForIframes() {
    document.querySelectorAll('iframe').forEach(observeIframe);
  }

  // Dash renders via React after DOMContentLoaded, so poll until iframes appear
  var mut = new MutationObserver(function () {
    scanForIframes();
  });

  mut.observe(document.documentElement, { childList: true, subtree: true });

  // Also check immediately and on load
  scanForIframes();
  window.addEventListener('load', scanForIframes);
})();
