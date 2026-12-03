#!/usr/bin/env python3
"""Rebuild the structured data (JSON-LD) that helps Google and AI search tools read the site.

Run from the repository root after changing FAQs, plan prices or shop products:

    python3 tools/build-structured-data.py

It reads what is visible on each page, so the structured data always matches the page:
- FAQPage: every root page with an FAQ list (<div class="faq ..."> of <details>).
- Pricing (pricing.html): the monthly plans and the POS and kiosk bundle.
- Shop (shop.html): each product card and its options, with prices before VAT.
- Breadcrumbs: every root page except the homepage and 404 (Home > section > page when <main> has a
  breadcrumb link, otherwise Home > page).
- Service on the sector pages (restaurants, cafes, takeaways, events and festivals, food halls, retail),
  priced from the plans on pricing.html.
- AboutPage (why-us), ContactPage (book-a-demo), CollectionPage (blog) and Event (eurocis-2027).
- WebSite on the homepage, and the glossary terms (DefinedTermSet) on glossary.html.

Each block is written just before </head> as <script type="application/ld+json" data-schema="...">
and is replaced in place on later runs. No dependencies beyond Python 3.
"""
import glob
import html
import json
import os
import re

SITE = 'https://www.oneplustwo.co.uk'
ORG_REF = {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'OnePlusTwo', 'url': SITE + '/'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def text(fragment):
    """Visible text of an HTML fragment, on one line."""
    fragment = re.sub(r'<[^>]+>', ' ', fragment)
    return re.sub(r'\s+', ' ', html.unescape(fragment)).strip()


def put_block(page, name, data):
    """Insert or replace one JSON-LD block in the page's <head>. Returns the new page."""
    tag = f'<script type="application/ld+json" data-schema="{name}">'
    pattern = re.compile(re.escape(tag) + r'.*?</script>\n?', re.S)
    page = pattern.sub('', page)
    if data is None:
        return page
    block = tag + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '</script>\n'
    return page.replace('</head>', block + '</head>', 1)


def faq_schema(page, slug):
    main = page[page.find('<main'):page.find('</main>')]
    pairs = re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', main, re.S)
    hidden_faq = re.search(r'<section[^>]*\bhidden\b[^>]*>(?:(?!</section>).)*class="faq', main, re.S)
    if not pairs or hidden_faq:
        return None
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'url': f'{SITE}/{slug}' if slug != 'index' else f'{SITE}/',
        'mainEntity': [
            {'@type': 'Question', 'name': text(q),
             'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}}
            for q, a in pairs
        ],
    }


def gbp(pence):
    return f'{int(pence) / 100:.2f}'


def price_spec(amount, monthly=False):
    spec = {'@type': 'UnitPriceSpecification' if monthly else 'PriceSpecification',
            'price': amount, 'priceCurrency': 'GBP', 'valueAddedTaxIncluded': False}
    if monthly:
        spec.update({'unitCode': 'MON', 'unitText': 'per month', 'referenceQuantity': {
            '@type': 'QuantitativeValue', 'value': 1, 'unitCode': 'MON'}})
    return spec


def pricing_schema(page):
    offers = []
    for block in re.findall(r'<article class="plan[^"]*">(.*?)</article>', page, re.S):
        name = text(re.search(r'<h2>(.*?)</h2>', block, re.S).group(1))
        amount = re.search(r'plan-amount">£([\d.,]+)<', block).group(1).replace(',', '')
        desc = text(re.search(r'</h2>\s*<p>(.*?)</p>', block, re.S).group(1))
        features = [text(f) for f in re.findall(r'<li>(.*?)</li>', block, re.S)]
        offers.append({'@type': 'Offer', 'name': f'{name} plan', 'description': desc + ' Includes: ' + ', '.join(features) + '.',
                       'price': amount, 'priceCurrency': 'GBP', 'url': f'{SITE}/pricing',
                       'priceSpecification': price_spec(amount, monthly=True)})
    bundle = re.search(r'id="kiosk-bundle">(.*?)</div></div>', page, re.S)
    if bundle:
        amount = re.search(r'plan-amount">£([\d.,]+)<', bundle.group(1)).group(1)
        desc = ' '.join(text(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', bundle.group(1), re.S))
        offers.append({'@type': 'Offer', 'name': 'POS and kiosk bundle (software licences only)', 'description': desc,
                       'price': amount, 'priceCurrency': 'GBP', 'url': f'{SITE}/pricing#kiosk-bundle',
                       'priceSpecification': price_spec(amount, monthly=True)})
    kiosk = re.search(r'Kiosk software on its own is £([\d.,]+) a month', page)
    if kiosk:
        offers.append({'@type': 'Offer', 'name': 'Self-service kiosk software', 'description': text(kiosk.group(0)) + ' + VAT.',
                       'price': kiosk.group(1), 'priceCurrency': 'GBP', 'url': f'{SITE}/pricing#kiosk-bundle',
                       'priceSpecification': price_spec(kiosk.group(1), monthly=True)})
    if not offers:
        return None
    return {
        '@context': 'https://schema.org',
        '@type': 'Service',
        'serviceType': 'Point of sale (EPOS) software',
        'provider': ORG_REF,
        'name': 'OnePlusTwo POS software',
        'description': 'Cloud-based point of sale (EPOS) software for hospitality and retail businesses in the UK. Prices are per month and exclude VAT. Hardware is a separate one-off cost.',
        'areaServed': 'GB',
        'url': f'{SITE}/pricing',
        'offers': offers,
    }


def attr(tag, name):
    m = re.search(name + r"""=(['"])(.*?)\1""", tag, re.S)
    return html.unescape(m.group(2)) if m else None


BRANDS = ['Sunmi', 'iMin', 'Honor', 'Artech', 'PAX', 'Zebra']
DELIVERY, DELIVERY_KIOSK = '9.95', '19.95'


def brand_for(*texts):
    """The one manufacturer named in the option's text, or None when none or several are named."""
    found = {b for b in BRANDS for t in texts if t and re.search(r'\b' + b + r'\b', t, re.I)}
    return found.pop() if len(found) == 1 else None


def shipping(amount):
    """Next day courier delivery in the UK at a flat rate (see the terms of sale)."""
    day = lambda lo, hi: {'@type': 'QuantitativeValue', 'minValue': lo, 'maxValue': hi, 'unitCode': 'DAY'}
    return {'@type': 'OfferShippingDetails',
            'shippingRate': {'@type': 'MonetaryAmount', 'value': amount, 'currency': 'GBP'},
            'shippingDestination': {'@type': 'DefinedRegion', 'addressCountry': 'GB'},
            'deliveryTime': {'@type': 'ShippingDeliveryTime', 'handlingTime': day(0, 1), 'transitTime': day(1, 1)}}


def shop_schema(page):
    """One Product per shop option (each model is its own product, with its own brand, image and price)."""
    products = []
    for card in re.findall(r'(<article class="shop-card".*?</article>)', page, re.S):
        head = card[:card.index('>') + 1]
        pid, name = attr(head, 'data-product'), attr(head, 'data-name')
        img_tag = re.search(r'<img[^>]*data-shop-img[^>]*>', card) or re.search(r'<img[^>]*>', card)
        card_image = attr(img_tag.group(0), 'src') if img_tag else None
        desc_m = re.search(r'</h3>\s*<p>(.*?)</p>', card, re.S)
        card_desc = text(desc_m.group(1)) if desc_m else ''
        rate = DELIVERY_KIOSK if pid.startswith('kiosk') else DELIVERY
        options = re.findall(r'<option ([^>]*)>(.*?)</option>', card, re.S) or [('', name)]
        for opt, label in options:
            value = attr(opt, 'value') if opt else None
            amount = gbp((attr(opt, 'data-price') if opt else None) or attr(head, 'data-price'))
            opt_desc = attr(opt, 'data-desc') if opt else None
            image = (attr(opt, 'data-img') if opt else None) or card_image
            title = f'{name}: {value.replace("Desktop POS: ", "")}' if value else name
            url = (f'{SITE}/shop?product={pid}&option={value}#product-{pid}' if value else f'{SITE}/shop#product-{pid}').replace(' ', '%20')
            product = {'@type': 'Product', 'name': title, 'description': ' '.join(x for x in (card_desc, opt_desc) if x),
                       'url': url, 'offers': {
                           '@type': 'Offer', 'price': amount, 'priceCurrency': 'GBP', 'url': url,
                           'priceSpecification': price_spec(amount),
                           'availability': 'https://schema.org/InStock',
                           'itemCondition': 'https://schema.org/NewCondition',
                           'shippingDetails': shipping(rate),
                           'seller': ORG_REF}}
            brand = brand_for(value, opt_desc, name if not value else None)
            if brand:
                product['brand'] = {'@type': 'Brand', 'name': brand}
            if image:
                product['image'] = SITE + image if image.startswith('/') else image
            products.append(product)
    if not products:
        return None
    return {
        '@context': 'https://schema.org',
        '@type': 'ItemList',
        'name': 'OnePlusTwo POS hardware',
        'description': 'POS hardware sold online by OnePlusTwo. Prices exclude VAT and do not include software.',
        'url': f'{SITE}/shop',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': p} for i, p in enumerate(products)],
    }


def breadcrumb_schema(page, slug):
    main = page[page.find('<main'):page.find('</main>')]
    crumb = re.search(r'<a class="breadcrumb" href="(/[^"]*)">(.*?)</a>', main, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', main, re.S)
    if slug in NO_BREADCRUMB or not h1:
        return None
    title = re.search(r'<title>(.*?)</title>', page, re.S)
    name = text(title.group(1)).split(' | ')[0] if title else text(h1.group(1))
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
    if crumb:
        items.append({'@type': 'ListItem', 'position': 2, 'name': text(crumb.group(2)), 'item': SITE + crumb.group(1)})
    items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': name, 'item': f'{SITE}/{slug}'})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}


# Pages that are not part of the site's navigation tree get no breadcrumb.
NO_BREADCRUMB = {'index', '404'}

# Sector pages: OnePlusTwo's EPOS service for each type of business, priced by the monthly plans.
SECTORS = {'restaurants': 'Restaurant EPOS system', 'cafes': 'Cafe EPOS system', 'takeaways': 'Takeaway EPOS system',
           'events-and-festivals': 'Event and festival EPOS system', 'food-halls': 'Food hall EPOS system',
           'retail': 'Retail EPOS system'}


def plan_prices(pricing_page):
    return sorted(float(a.replace(',', '')) for a in re.findall(r'<article class="plan[^"]*">.*?plan-amount">£([\d.,]+)<', pricing_page, re.S))


def sector_schema(page, slug, prices):
    if slug not in SECTORS or not prices:
        return None
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    return {'@context': 'https://schema.org', '@type': 'Service', 'name': SECTORS[slug],
            'serviceType': 'Point of sale (EPOS) software', 'provider': ORG_REF, 'areaServed': 'GB',
            'url': f'{SITE}/{slug}', 'description': html.unescape(desc.group(1)) if desc else None,
            'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'GBP', 'lowPrice': f'{prices[0]:.2f}',
                       'highPrice': f'{prices[-1]:.2f}', 'offerCount': len(prices), 'url': f'{SITE}/pricing',
                       'description': 'Monthly software plans, prices exclude VAT. Hardware is a separate one-off cost.'}}


def page_type_schema(page, slug):
    """AboutPage, ContactPage, blog CollectionPage and the EuroCIS Event."""
    title = re.search(r'<title>(.*?)</title>', page, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', page)
    base = {'@context': 'https://schema.org', 'url': f'{SITE}/{slug}', 'name': text(title.group(1)) if title else None,
            'description': html.unescape(desc.group(1)) if desc else None, 'isPartOf': {'@type': 'WebSite', 'url': SITE + '/'}}
    if slug == 'why-us':
        return {**base, '@type': 'AboutPage', 'about': ORG_REF, 'mainEntity': ORG_REF}
    if slug == 'book-a-demo':
        return {**base, '@type': 'ContactPage', 'about': ORG_REF}
    if slug == 'blog':
        main = page[page.find('<main'):page.find('</main>')]
        posts = re.findall(r'<a class="post-link" href="(/blog/[^"]+)">.*?<h3>(.*?)</h3>', main, re.S)
        return {**base, '@type': 'CollectionPage', 'publisher': ORG_REF, 'mainEntity': {
            '@type': 'ItemList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'url': SITE + u, 'name': text(n)} for i, (u, n) in enumerate(posts)]}}
    if slug == 'eurocis-2027':
        main = text(page[page.find('<main'):page.find('</main>')])
        if '16 to 18 February 2027' not in main or 'Hall 5, Booth 5A10' not in main:
            return None
        return {'@context': 'https://schema.org', '@type': 'Event',
                'name': 'OnePlusTwo at EuroCIS 2027 (Hall 5, Booth 5A10)',
                'description': base['description'], 'url': base['url'],
                'startDate': '2027-02-16', 'endDate': '2027-02-18',
                'eventStatus': 'https://schema.org/EventScheduled',
                'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                'location': {'@type': 'Place', 'name': 'Messe Düsseldorf, Hall 5, Booth 5A10',
                             'address': {'@type': 'PostalAddress', 'addressLocality': 'Düsseldorf', 'addressCountry': 'DE'}},
                'organizer': ORG_REF,
                'image': SITE + '/assets/img/og/eurocis-2027.jpg'}
    return None


def website_schema():
    return {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'OnePlusTwo', 'url': SITE + '/',
            'inLanguage': 'en-GB', 'publisher': ORG_REF}


def glossary_schema(page):
    items = re.findall(r'<div class="glossary-item" id="([^"]+)"><dt>(.*?)</dt><dd>(.*?)<a class="text-link"', page, re.S)
    if not items:
        return None
    return {'@context': 'https://schema.org', '@type': 'DefinedTermSet', 'name': 'EPOS and POS glossary',
            'url': f'{SITE}/glossary', 'hasDefinedTerm': [
                {'@type': 'DefinedTerm', 'name': text(n), 'description': text(d), 'url': f'{SITE}/glossary#{i}'}
                for i, n, d in items]}


def main():
    changed = []
    with open(os.path.join(ROOT, 'pricing.html'), encoding='utf-8') as f:
        prices = plan_prices(f.read())
    for path in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        slug = os.path.basename(path)[:-5]
        with open(path, encoding='utf-8') as f:
            page = f.read()
        new = put_block(page, 'faq', faq_schema(page, slug))
        new = put_block(new, 'breadcrumb', breadcrumb_schema(new, slug))
        new = put_block(new, 'service', sector_schema(new, slug, prices))
        new = put_block(new, 'page', page_type_schema(new, slug))
        if slug == 'index':
            new = put_block(new, 'website', website_schema())
        if slug == 'glossary':
            new = put_block(new, 'glossary', glossary_schema(new))
        if slug == 'pricing':
            new = put_block(new, 'pricing', pricing_schema(new))
        if slug == 'shop':
            new = put_block(new, 'products', shop_schema(new))
        if new != page:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new)
            changed.append(os.path.basename(path))
    print('Updated:', ', '.join(changed) if changed else 'nothing')


if __name__ == '__main__':
    main()
