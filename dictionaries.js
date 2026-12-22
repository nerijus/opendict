// Fill the table from the list OpenDict itself uses
(function () {
  var body = document.getElementById('dictionaries');
  var lang = document.documentElement.lang;
  fetch('/opendict-addons/opendict-add-ons.xml')
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
    .then(function (text) {
      var doc = new DOMParser().parseFromString(text, 'text/xml');
      var rows = Array.from(doc.getElementsByTagName('add-on')).map(function (a) {
        function get(tag) { return a.getElementsByTagName(tag)[0].textContent; }
        return { name: get('name'), url: get('url'), size: Number(get('size')) };
      });
      if (!rows.length) return;
      rows.sort(function (a, b) { return a.name.localeCompare(b.name, lang); });
      body.textContent = '';
      rows.forEach(function (d) {
        var tr = body.insertRow(), link = document.createElement('a');
        link.href = d.url;
        link.textContent = d.name;
        tr.insertCell().appendChild(link);
        tr.insertCell().textContent = d.size < 1000 ? d.size + ' KB'
          : (d.size / 1000).toLocaleString(lang, { maximumFractionDigits: 1 }) + ' MB';
      });
    })
    .catch(function () { /* the link in the table stays */ });
})();
