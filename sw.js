/* Offline support for the backup site: page first from the network (so updates arrive),
   everything else (PDFs, recordings) from the device copy. Recordings answer Range requests,
   which Safari's audio player needs. */
var CACHE = "pcap-offline-v2";
self.addEventListener("install", function (e) { self.skipWaiting(); });
self.addEventListener("activate", function (e) {
  /* drop older offline copies once this version is active */
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf("pcap-offline-") === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function rangeResponse(req, res) {
  var range = req.headers.get("range");
  if (!range) return res;
  return res.arrayBuffer().then(function (buf) {
    var m = /bytes=(\d*)-(\d*)/.exec(range) || [], size = buf.byteLength;
    var start = m[1] ? parseInt(m[1], 10) : 0, end = m[2] ? parseInt(m[2], 10) : size - 1;
    if (!m[1] && m[2]) { start = size - parseInt(m[2], 10); end = size - 1; }
    end = Math.min(end, size - 1);
    if (start > end || start >= size) return new Response(null, { status: 416, headers: { "Content-Range": "bytes */" + size } });
    return new Response(buf.slice(start, end + 1), {
      status: 206,
      headers: {
        "Content-Type": res.headers.get("Content-Type") || "audio/mpeg",
        "Content-Range": "bytes " + start + "-" + end + "/" + size,
        "Content-Length": String(end - start + 1),
        "Accept-Ranges": "bytes"
      }
    });
  });
}

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;
  /* only the app page itself (not a PDF opened in a new tab) is network-first and stored as index.html */
  var isPage = /\/(index\.html)?$/.test(new URL(req.url).pathname);
  if (isPage) {
    e.respondWith(fetch(req).then(function (r) {
      if (r.ok) { var copy = r.clone(); caches.open(CACHE).then(function (c) { c.put("index.html", copy); }); }
      return r;
    }).catch(function () {
      return caches.match("index.html", { ignoreSearch: true }).then(function (r) { return r || caches.match("./"); });
    }));
    return;
  }
  /* "download again" asks for a fresh copy: go to the network, keep the saved copy only as a fallback */
  if (req.cache === "reload") {
    e.respondWith(fetch(req).catch(function () { return caches.match(req.url, { ignoreSearch: true }); }));
    return;
  }
  e.respondWith(caches.match(req.url, { ignoreSearch: true }).then(function (hit) {
    if (hit) return rangeResponse(req, hit);
    return fetch(req);
  }));
});
