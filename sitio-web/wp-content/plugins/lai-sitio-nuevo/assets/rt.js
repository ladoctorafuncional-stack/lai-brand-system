/* LAI · runtime mínimo para páginas exportadas del canvas (DCLogic) */
(function () {
  'use strict';
  function DCLogic(p) { this.props = p || {}; this.state = {}; }
  DCLogic.prototype.setState = function (o) {
    var s = this.state, k;
    if (typeof o === 'function') o = o(s);
    for (k in o) s[k] = o[k];
    var self = this;
    if (!self.__q) { self.__q = true; Promise.resolve().then(function () { self.__q = false; self.__update(); }); }
  };
  window.DCLogic = DCLogic;

  var RX = /\{\{\s*([^}]+?)\s*\}\}/g;
  function lookup(expr, scope) {
    expr = expr.trim();
    if (expr === 'true') return true;
    if (expr === 'false') return false;
    if (expr === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(expr)) return +expr;
    var parts = expr.split('.'), v = scope;
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  function only(str) { var m = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/.exec(str); return m ? m[1] : null; }
  function interp(str, scope) {
    return str.replace(RX, function (_, e) { var v = lookup(e, scope); return v == null ? '' : String(v); });
  }
  function sig(v) { try { return JSON.stringify(v); } catch (e) { return String(Math.random()); } }

  // Compila un nodo de plantilla en DOM real + lista de "updaters"
  function build(tplNode, scope, ups, refs) {
    if (tplNode.nodeType === 3) {
      var t = document.createTextNode('');
      var raw = tplNode.nodeValue;
      if (raw.indexOf('{{') < 0) { t.nodeValue = raw; return [t]; }
      var f = function (sc) { t.nodeValue = interp(raw, sc); };
      f(scope); ups.push(f);
      return [t];
    }
    if (tplNode.nodeType !== 1) return [tplNode.cloneNode(true)];
    var tag = tplNode.tagName.toLowerCase();
    if (tag === 'sc-for' || tag === 'sc-if') return block(tplNode, tag, scope, ups, refs);
    var el = document.createElement(tag === 'svg' || tplNode.namespaceURI !== 'http://www.w3.org/1999/xhtml' ? tag : tag);
    if (tplNode.namespaceURI && tplNode.namespaceURI !== 'http://www.w3.org/1999/xhtml') el = document.createElementNS(tplNode.namespaceURI, tplNode.tagName);
    var attrs = tplNode.attributes;
    for (var i = 0; i < attrs.length; i++) (function (a) {
      var name = a.name, val = a.value;
      if (/^hint-/.test(name)) return;
      if (name === 'ref') { var fn = lookup(only(val) || '', scope); if (typeof fn === 'function') refs.push([fn, el]); return; }
      if (/^on[a-z]+$/.test(name) && val.indexOf('{{') >= 0) {
        var ev = name.slice(2), cur = { sc: scope };
        el.addEventListener(ev, function (e) { var h = lookup(only(val), cur.sc); if (typeof h === 'function') h(e); });
        ups.push(function (sc) { cur.sc = sc; });
        return;
      }
      if (val.indexOf('{{') < 0) { el.setAttribute(name, val); return; }
      var set = function (sc) {
        var o = only(val), v = o ? lookup(o, sc) : interp(val, sc);
        if (v === false || v == null) el.removeAttribute(name); else el.setAttribute(name, v === true ? '' : String(v));
      };
      set(scope); ups.push(set);
    })(attrs[i]);
    var src = tag === 'template' ? tplNode.content : tplNode;
    for (var c = src.firstChild; c; c = c.nextSibling) {
      var out = build(c, scope, ups, refs);
      for (var j = 0; j < out.length; j++) el.appendChild(out[j]);
    }
    return [el];
  }

  function block(tplNode, tag, scope, ups, refs) {
    var start = document.createComment(tag), end = document.createComment('/' + tag);
    var expr = only(tplNode.getAttribute(tag === 'sc-for' ? 'list' : 'value') || '') || 'false';
    var as = tplNode.getAttribute('as') || 'item';
    var last = null, items = [];
    function child(sc, item, idx) { var c = Object.create(sc); c[as] = item; c.$index = idx; return c; }
    function render(sc) {
      var v = lookup(expr, sc);
      last = sig(v); items = [];
      var nodes = [], r = [];
      var list = tag === 'sc-if' ? (v ? [null] : []) : (v || []);
      list.forEach(function (item, idx) {
        var u = [], csc = tag === 'sc-if' ? sc : child(sc, item, idx);
        for (var c = tplNode.firstChild; c; c = c.nextSibling) nodes = nodes.concat(build(c, csc, u, r));
        items.push(u);
      });
      return { nodes: nodes, refs: r };
    }
    var first = render(scope);
    first.refs.forEach(function (x) { refs.push(x); });
    ups.push(function (sc) {
      var v = lookup(expr, sc), s = sig(v);
      if (s === last) {
        items.forEach(function (u, idx) { var csc = tag === 'sc-if' ? sc : child(sc, v[idx], idx); u.forEach(function (f) { f(csc); }); });
        return;
      }
      var p = start.parentNode, n = start.nextSibling;
      while (n && n !== end) { var nx = n.nextSibling; p.removeChild(n); n = nx; }
      var res = render(sc);
      res.nodes.forEach(function (nd) { p.insertBefore(nd, end); });
      res.refs.forEach(function (x) { x[0](x[1]); });
      if (window.ScrollTrigger) setTimeout(function () { window.ScrollTrigger.refresh(); }, 50);
    });
    return [start].concat(first.nodes, [end]);
  }

  function boot() {
    var host = document.querySelector('x-dc');
    var tpl = document.getElementById('dc-tpl');
    var code = document.getElementById('dc-logic').textContent;
    var Component = new Function('DCLogic', code + '\n;return Component;')(DCLogic);
    var comp = new Component({});
    var ups = [], refs = [];
    var vals = comp.renderVals();
    var frag = document.createDocumentFragment();
    for (var c = tpl.content.firstChild; c; c = c.nextSibling) build(c, vals, ups, refs).forEach(function (n) { frag.appendChild(n); });
    host.appendChild(frag);
    refs.forEach(function (x) { x[0](x[1]); });
    comp.__update = function () { var v = comp.renderVals(); ups.forEach(function (u) { u(v); }); };
    if (comp.componentDidMount) comp.componentDidMount();
    if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t) setTimeout(function () { t.scrollIntoView(); }, 60); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
