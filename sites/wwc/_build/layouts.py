# -*- coding: utf-8 -*-
"""Reusable bilingual layout (Laravel @extends('layouts.app') equivalent)."""
import html
import json
from urllib.parse import quote

from config import SITE, OFFICES, NAV
from services import SERVICES
from i18n import (LOCALES, get_locale, load_ui, t, asset, page_href,
                  switch_href, other_locale, abs_url)
from widgets import asia_entity_block

NAV_KEYS = {
    "index.html": "home",
    "services.html": "services",
    "about.html": "about",
    "presence.html": "presence",
    "where-to-buy.html": "stores",
    "where-to-buy.html#pago-proveedores": "pago",
    "tracking.html": "tracking",
    "faq.html": "faq",
    "contact.html": "contact",
}

ROBOTS_DEFAULT = "index,follow,max-image-preview:large"


def svc_url(s):
    return "services/%s.html" % (s.get("slug_en") or s["slug"])


def svc_name(s, locale):
    if get_locale(locale).code == "en":
        return s.get("nav_en") or s["nav"]
    return s["nav"]


def wa_link(locale, text=None, region=None):
    text = text or t(load_ui(locale), "wa_text")
    num = SITE["whatsapp_china"] if region == "china" else SITE["whatsapp"]
    # api.whatsapp.com is more reliable across desktop browsers than wa.me alone
    return "https://api.whatsapp.com/send?phone=%s&text=%s" % (num, quote(text))


def lang_switcher(locale, current_file):
    loc = get_locale(locale)
    ui = load_ui(loc)
    href = html.escape(switch_href(current_file, loc))
    label = html.escape(t(ui, "lang.label"))
    items = []
    for code in LOCALES:
        if code == loc.code:
            items.append('<a href="%s" class="active" hreflang="%s" lang="%s" aria-current="true" title="%s">%s</a>'
                         % (html.escape(page_href(current_file, loc)), code, code,
                            html.escape(t(ui, "lang." + code)), code.upper()))
        else:
            items.append('<a href="%s" hreflang="%s" lang="%s" title="%s">%s</a>'
                         % (href, code, code, html.escape(t(ui, "lang." + code)), code.upper()))
    return '<div class="wwc-lang" role="group" aria-label="%s">%s</div>' % (
        label, "".join(items))


def topbar(locale, current_file):
    loc = get_locale(locale)
    ui = load_ui(loc)
    e = lambda key: html.escape(t(ui, key))
    return f"""
        <div class="wwc-topbar">
            <div class="container">
                <div class="wwc-topbar-inner">
                    <div class="wwc-topbar-left">
                        <a href="tel:{SITE['phone_raw']}"><i class="fa-solid fa-phone"></i><span>{SITE['phone_display']}</span></a>
                        <a href="mailto:{SITE['email']}"><i class="fa-solid fa-envelope"></i><span>{SITE['email']}</span></a>
                    </div>
                    <div class="wwc-topbar-right">
                        <a href="{SITE['login_url']}">{e('login')}</a>
                        <a href="{SITE['register_url']}">{e('register_free')}</a>
                        {lang_switcher(loc, current_file)}
                    </div>
                </div>
            </div>
        </div>
"""


# ══════════════════════════════════════════════════════════════ HEAD
def head(locale="es", *, title, desc, url="index.html", keywords="", og_type="website",
         schema=None, canonical=None, noindex=False, og_image=None):
    loc = get_locale(locale)
    ui = load_ui(loc)
    alt = get_locale(other_locale(loc))
    canonical = canonical or abs_url(SITE["domain"], url, loc)
    robots = "noindex,follow" if noindex else ROBOTS_DEFAULT
    a = lambda p: html.escape(asset(p, loc))
    og_img = og_image or (SITE["domain"].rstrip("/") + "/assets/img/og-image.png")
    og_alt = html.escape(t(ui, "og_alt"))
    schema_html = ""
    if schema:
        for blob in (schema if isinstance(schema, list) else [schema]):
            schema_html += '\n<script type="application/ld+json">%s</script>' % json.dumps(
                blob, ensure_ascii=False, separators=(",", ":"))
    hreflang = ""
    if not noindex:
        for code in LOCALES:
            hreflang += '<link rel="alternate" hreflang="%s" href="%s">\n' % (
                code, abs_url(SITE["domain"], url, code))
        hreflang += '<link rel="alternate" hreflang="x-default" href="%s">\n' % abs_url(
            SITE["domain"], url, "es")
    kw = '<meta name="keywords" content="%s">\n' % html.escape(keywords) if keywords else ""
    return f"""<!DOCTYPE html>
<html lang="{loc.html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{kw}<meta name="author" content="{SITE['legal']}">
<meta name="application-name" content="{SITE['name']}">
<meta name="robots" content="{robots}">
<meta name="googlebot" content="{robots}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="format-detection" content="telephone=yes">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{canonical}">
{hreflang}
<!-- Open Graph -->
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:locale" content="{loc.og_locale}">
<meta property="og:locale:alternate" content="{alt.og_locale}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:secure_url" content="{og_img}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<link rel="image_src" href="{og_img}">

<!-- Twitter / X -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{og_alt}">

<!-- Geo -->
<meta name="geo.region" content="US-FL">
<meta name="geo.placename" content="Miami">
<meta name="ICBM" content="25.7959,-80.2871">

<link rel="icon" href="{a('assets/img/brand/favicon.svg')}" type="image/svg+xml">
<link rel="alternate icon" href="{a('favicon.ico')}">
<link rel="apple-touch-icon" sizes="180x180" href="{a('assets/img/brand/apple-touch-icon.png')}">
<link rel="manifest" href="{a('site.webmanifest')}">
<meta name="theme-color" content="#101010">
<meta name="msapplication-TileColor" content="#101010">

<link rel="dns-prefetch" href="https://cdnjs.cloudflare.com">
<link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin>

<link rel="stylesheet" href="{a('assets/lx/css/bootstrap.min.css')}">
<link rel="stylesheet" href="{a('assets/lx/css/plugins.css')}">
<link rel="stylesheet" href="{a('assets/lx/css/swiper.css')}">
<link rel="stylesheet" href="{a('assets/lx/css/swiper-custom-1.css')}?v=23">
<link rel="stylesheet" href="{a('assets/lx/css/style.css')}">
<link rel="stylesheet" href="{a('assets/lx/css/coloring.css')}">
<link rel="stylesheet" href="{a('assets/lx/css/scheme-01.css')}">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
<link rel="stylesheet" href="{a('assets/lx/css/wwc.css')}?v=32">
<link rel="stylesheet" href="{a('assets/lx/css/svc-page.css')}?v=7">{schema_html}
</head>
<body>
<a class="skip-link" href="#content">{html.escape(t(ui, 'skip_content'))}</a>
<div id="wrapper">
<div id="de-loader"></div>
<a href="#" id="back-to-top"></a>
"""


# ══════════════════════════════════════════════════════════════ HEADER
def _nav_href(href, locale):
    """Support hash links like where-to-buy.html#pago-proveedores."""
    if "#" in href:
        base, frag = href.split("#", 1)
        return html.escape(page_href(base, locale) + "#" + frag)
    return html.escape(page_href(href, locale))


def header(locale="es", current_file="index.html"):
    loc = get_locale(locale)
    ui = load_ui(loc)
    ph = lambda f: html.escape(page_href(f, loc))
    items = ""
    for n in NAV:
        nav_key = n.get("nav_key") or NAV_KEYS.get(n["href"], "")
        label = html.escape(t(ui, "nav." + nav_key, n["label"]) if nav_key else n["label"])
        href = _nav_href(n["href"], loc)
        if n.get("children") == "SERVICES":
            # Parent "Servicios" links to /services; do not duplicate "view all" in dropdown.
            links = "".join(
                '<li><a href="%s">%s</a></li>' % (ph(svc_url(s)), html.escape(svc_name(s, loc)))
                for s in SERVICES)
            items += f"""                                    <li class="menu-item-has-children has-child"><a class="menu-item" href="{ph('services.html')}">{label}</a><span></span>
                                        <ul>
                                            {links}
                                        </ul>
                                    </li>
"""
        else:
            items += f'                                    <li><a class="menu-item" href="{href}">{label}</a></li>\n'

    logo = html.escape(asset("assets/img/brand/logo-lockup.png", loc))
    register = html.escape(t(ui, "register_free"))
    return f"""
        <div class="wwc-header-stick">
        {topbar(loc, current_file)}
        <header class="header-static transparent">
            <div class="container">
                <div class="row">
                    <div class="col-md-12">
                        <div class="de-flex sm-pt10">
                            <div class="de-flex-col">
                                <div id="logo">
                                    <a href="{ph('index.html')}" class="wwc-lockup" aria-label="{html.escape(t(ui, 'brand_home_aria'))}">
                                        <img class="logo-main" src="{logo}" alt="World Wide Commerce">
                                        <img class="logo-scroll" src="{logo}" alt="">
                                        <img class="logo-mobile" src="{logo}" alt="">
                                    </a>
                                </div>
                            </div>
                            <div class="de-flex-col header-col-mid">
                                <ul id="mainmenu">
{items}                                </ul>
                            </div>
                            <div class="de-flex-col">
                                <div class="menu_side_area">
                                    <a href="{SITE['register_url']}" class="btn-main btn-line fx-slide" data-hover="{register}"><span>{register}</span></a>
                                    <span id="menu-btn"></span>
                                </div>
                                <div id="btn-extra"><span></span><span></span></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </header>
        </div>
        <div class="no-bottom no-top" id="content">
            <div id="top"></div>
"""


# ══════════════════════════════════════════════════════════════ FOOTER
def footer(locale="es", current_file="index.html"):
    loc = get_locale(locale)
    ui = load_ui(loc)
    ph = lambda f: html.escape(page_href(f, loc))
    e = lambda key: html.escape(t(ui, key))
    svc_links = "".join('<li><a href="%s">%s</a></li>' % (ph(svc_url(s)), html.escape(svc_name(s, loc)))
                        for s in SERVICES[:6])
    extra_svcs = "".join("<li>%s</li>" % html.escape(svc_name(s, loc)) for s in SERVICES[:8])
    miami = html.escape(", ".join(OFFICES[0]["lines"][:2]))
    logo = html.escape(asset("assets/img/brand/logo-lockup.png", loc))
    arrow = html.escape(asset("assets/lx/img/up-right-arrow.webp", loc))
    wa = wa_link(loc)
    company = [
        ("index.html", e("nav.home")),
        ("about.html", e("nav.about")),
        ("presence.html", e("nav.presence")),
        ("where-to-buy.html", e("nav.stores")),
        ("tracking.html", e("nav.tracking")),
        ("faq.html", e("nav.faq")),
        ("contact.html", e("nav.contact")),
        ("terms.html", e("footer.terms")),
        ("privacy.html", e("footer.privacy")),
    ]
    company_links = "\n".join(
        '                                        <li><a href="%s">%s</a></li>' % (ph(f), label)
        for f, label in company)
    scripts = "\n".join(
        '<script src="%s"></script>' % html.escape(
            asset(p, loc) + ("?v=27" if p.endswith(("custom-marquee.js", "custom-swiper-1.js", "wwc.js", "designesia.js")) else ("?v=4" if p.endswith("svc-page.js") else ""))
        ) for p in (
            "assets/lx/js/plugins.js", "assets/lx/js/designesia.js", "assets/lx/js/swiper.js",
            "assets/lx/js/custom-swiper-1.js", "assets/lx/js/custom-marquee.js",
            "assets/js/wwc.js", "assets/js/svc-page.js"))
    return f"""        </div>

        <footer class="text-light section-dark">
            <div class="container">
                <div class="row g-4 justify-content-between">
                    <div class="col-md-6">
                        <a href="{ph('index.html')}" class="wwc-lockup d-inline-flex mb-3" aria-label="{e('brand_home_aria')}">
                            <img src="{logo}" class="wwc-logo" alt="World Wide Commerce">
                        </a>
                        <div class="spacer-single"></div>
                        <div class="row g-4">
                            <div class="col-md-6">
                                <div class="widget">
                                    <h5>{e('footer.services')}</h5>
                                    <ul>
                                        {svc_links}
                                        <li><a href="{ph('services.html')}">{e('common.see_all')}</a></li>
                                    </ul>
                                </div>
                            </div>
                            <div class="col-md-6">
                                <div class="widget">
                                    <h5>{e('footer.company')}</h5>
                                    <ul>
{company_links}
                                    </ul>
                                </div>
                            </div>
                        </div>
                        <div class="social-icons mb-sm-30">
                            <a href="{SITE['facebook']}" target="_blank" rel="noopener" aria-label="Facebook"><i class="fa-brands fa-facebook-f"></i></a>
                            <a href="{SITE['instagram']}" target="_blank" rel="noopener" aria-label="Instagram"><i class="fa-brands fa-instagram"></i></a>
                            <a href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
                            <a href="mailto:{SITE['email']}" aria-label="{e('labels.email_aria')}"><i class="fa-solid fa-envelope"></i></a>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="d-flex align-items-center justify-content-between">
                            <h2>{e('footer.contact')}</h2>
                            <img src="{arrow}" class="w-60px op-5" alt="">
                        </div>
                        <div class="widget">
                            <div class="op-5 fs-15">{e('labels.email')}</div>
                            <h3><a href="mailto:{SITE['email']}">{SITE['email']}</a></h3>
                            <div class="spacer-20"></div>
                            <div class="op-5 fs-15">{e('labels.phone')}</div>
                            <h3><a href="tel:{SITE['phone_raw']}">{SITE['phone_display']}</a></h3>
                            <div class="spacer-20"></div>
                            <div class="op-5 fs-15">{e('labels.miami_office')}</div>
                            <h3>{miami}</h3>
                            <div class="spacer-20"></div>
                        </div>
                    </div>
                </div>
                {asia_entity_block(loc, footer=True)}
            </div>
            <div class="subfooter">
                <div class="container">
                    <div class="row">
                        <div class="col-md-12 text-center">
                            © <span data-year>2026</span> {SITE['legal']}. {e('footer.rights')}
                        </div>
                    </div>
                </div>
            </div>
        </footer>
    </div>

    <div id="extra-wrap" class="text-light">
        <div id="btn-close"><span></span><span></span></div>
        <div id="extra-content">
            <img src="{logo}" class="wwc-logo" alt="World Wide Commerce">
            <div class="spacer-30-line"></div>
            <h5>{e('footer.services')}</h5>
            <ul class="ul-check">{extra_svcs}</ul>
            <div class="spacer-30-line"></div>
            <h5>{e('footer.contact')}</h5>
            <div><i class="fa-solid fa-phone me-2 op-5"></i><a href="tel:{SITE['phone_raw']}">{SITE['phone_display']}</a></div>
            <div><i class="fa-solid fa-location-dot me-2 op-5"></i>{miami}</div>
            <div><i class="fa-solid fa-envelope me-2 op-5"></i><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
            <div class="spacer-30-line"></div>
            <h5>{e('nav.about')}</h5>
            <p>{e('side_about')}</p>
            <div class="social-icons">
                <a href="{SITE['facebook']}" target="_blank" rel="noopener"><i class="fa-brands fa-facebook-f"></i></a>
                <a href="{SITE['instagram']}" target="_blank" rel="noopener"><i class="fa-brands fa-instagram"></i></a>
                <a href="{wa}" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i></a>
            </div>
        </div>
    </div>

{regions_popup(loc)}
{floating_contact(loc)}
{scripts}
</body>
</html>
"""


def floating_contact(locale="es"):
    loc = get_locale(locale)
    en = loc.code == "en"
    open_label = "Contact options" if en else "Opciones de contacto"
    close_label = "Close contact options" if en else "Cerrar opciones de contacto"
    phone_label = "Phone" if en else "Teléfono"
    wa_label = "WhatsApp"
    email_label = "Email" if en else "Correo"
    phone_href = "tel:%s" % SITE["phone_raw"]
    wa_href = "https://wa.me/%s" % SITE["whatsapp"]
    email_href = "mailto:clients@worldwidecommerce.us"
    return f"""
<div class="wwc-fab" data-wwc-fab data-label-open="{html.escape(open_label)}" data-label-close="{html.escape(close_label)}">
  <div class="wwc-fab__menu" id="wwc-fab-menu" data-wwc-fab-menu aria-hidden="true">
    <a class="wwc-fab__item wwc-fab__item--phone" href="{phone_href}" aria-label="{html.escape(phone_label)}">
      <i class="fas fa-phone" aria-hidden="true"></i><span>{html.escape(phone_label)}</span>
    </a>
    <a class="wwc-fab__item wwc-fab__item--wa" href="{wa_href}" target="_blank" rel="noopener" aria-label="{html.escape(wa_label)}">
      <i class="fab fa-whatsapp" aria-hidden="true"></i><span>{html.escape(wa_label)}</span>
    </a>
    <a class="wwc-fab__item wwc-fab__item--email" href="{email_href}" aria-label="{html.escape(email_label)}">
      <i class="fas fa-envelope" aria-hidden="true"></i><span>{html.escape(email_label)}</span>
    </a>
  </div>
  <button type="button" class="wwc-fab__toggle" data-wwc-fab-toggle
          aria-label="{html.escape(open_label)}" aria-expanded="false" aria-controls="wwc-fab-menu">
    <i class="fas fa-phone wwc-fab__icon is-active" data-wwc-fab-icon="phone" aria-hidden="true"></i>
    <i class="fab fa-whatsapp wwc-fab__icon" data-wwc-fab-icon="wa" aria-hidden="true"></i>
    <i class="fas fa-envelope wwc-fab__icon" data-wwc-fab-icon="email" aria-hidden="true"></i>
    <i class="fas fa-times wwc-fab__icon wwc-fab__icon--close" data-wwc-fab-icon="close" aria-hidden="true"></i>
  </button>
</div>
"""


def regions_popup(locale="es"):
    loc = get_locale(locale)
    en = loc.code == "en"
    img = html.escape(asset("assets/lx/img/stock/container-ship.webp", loc))
    contact = html.escape(page_href("contact.html", loc))
    register = html.escape(SITE["register_url"])
    title = "Ship with WWC worldwide" if en else "Enviá con WWC por el mundo"
    lead = ("One chain across Miami, Argentina and China — warehouses at origin and door delivery at destination."
            if en else
            "Una sola cadena entre Miami, Argentina y China — almacenes en origen y entrega a domicilio en destino.")
    cta = "Get a free quote" if en else "Pedí cotización gratis"
    reg = "Register free" if en else "Registrate gratis"
    close = "Continue browsing" if en else "Seguir navegando"
    hubs = (
        (("US", "Miami", "Own warehouse & HQ" if en else "Almacén propio y HQ"),
         ("AR", "Argentina", "Door-to-door delivery" if en else "Entrega puerta a puerta"),
         ("CN", "China", "Consolidation hubs" if en else "Hubs de consolidación"))
    )
    cards = "".join(
        '<article class="wwc-regions__hub"><span class="wwc-regions__code">%s</span>'
        '<b>%s</b><small>%s</small></article>' % (c, html.escape(t), html.escape(r))
        for c, t, r in hubs
    )
    return f"""
<div class="wwc-regions" id="wwc-regions" hidden data-wwc-regions>
  <div class="wwc-regions__backdrop" data-wwc-regions-close tabindex="-1"></div>
  <div class="wwc-regions__panel" role="dialog" aria-modal="true" aria-labelledby="wwc-regions-title">
    <button type="button" class="wwc-regions__x" data-wwc-regions-close aria-label="{html.escape(close)}">×</button>
    <div class="wwc-regions__media" style="background-image:url({img})"></div>
    <div class="wwc-regions__body">
      <div class="wwc-regions__eyebrow">World Wide Commerce</div>
      <h2 id="wwc-regions-title">{html.escape(title)}</h2>
      <p>{html.escape(lead)}</p>
      <div class="wwc-regions__hubs">{cards}</div>
      <div class="wwc-regions__actions">
        <a class="wwc-regions__btn" href="{contact}">{html.escape(cta)}</a>
        <a class="wwc-regions__btn wwc-regions__btn--ghost" href="{register}">{html.escape(reg)}</a>
      </div>
      <button type="button" class="wwc-regions__skip" data-wwc-regions-close>{html.escape(close)}</button>
    </div>
  </div>
</div>
"""


# ══════════════════════════════════════════════════════════════ RENDER
def render(content, locale="es", current_file="index.html", **meta):
    """head + header + content + footer. meta: title, desc, url, keywords,
    og_type, schema, canonical, noindex."""
    loc = get_locale(locale)
    meta.setdefault("url", current_file)
    return (head(loc, **meta)
            + header(loc, current_file)
            + content
            + footer(loc, current_file))
