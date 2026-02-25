# Shopify Liquid SEO Fixes

**Used by:** jewelseo-shopify, jewelseo-technical, jewelseo-images
**Purpose:** Ready-to-use Liquid code fixes for common Shopify SEO issues

---

## Fix 1 — Product Schema (JSON-LD in product.liquid)

```liquid
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": {{ product.title | json }},
  "url": "{{ shop.url }}{{ product.url }}",
  "description": {{ product.description | strip_html | json }},
  "sku": {{ product.selected_or_first_available_variant.sku | json }},
  "brand": {
    "@type": "Brand",
    "name": {{ shop.name | json }}
  },
  "image": [
    {% for image in product.images %}
      "{{ image | image_url: width: 1200 }}"{% unless forloop.last %},{% endunless %}
    {% endfor %}
  ],
  "offers": {
    "@type": "Offer",
    "url": "{{ shop.url }}{{ product.selected_or_first_available_variant.url }}",
    "priceCurrency": {{ cart.currency.iso_code | json }},
    "price": {{ product.selected_or_first_available_variant.price | money_without_currency | remove: ',' }},
    "availability": {% if product.available %}"https://schema.org/InStock"{% else %}"https://schema.org/OutOfStock"{% endif %},
    "seller": {
      "@type": "Organization",
      "name": {{ shop.name | json }}
    }
  }
  {% if product.metafields.reviews.rating %}
  ,"aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "{{ product.metafields.reviews.rating.value }}",
    "reviewCount": "{{ product.metafields.reviews.rating_count.value }}"
  }
  {% endif %}
}
</script>
```

## Fix 2 — Canonical Tag in theme.liquid

```liquid
<link rel="canonical" href="{{ canonical_url }}">
```

## Fix 3 — Collection Description Display

Add to collection template:
```liquid
{% if collection.description != blank %}
  <div class="collection-description">
    {{ collection.description }}
  </div>
{% endif %}
```

## Fix 4 — Preload Hero/LCP Image

```liquid
{%- if section.settings.hero_image -%}
  <link
    rel="preload"
    as="image"
    href="{{ section.settings.hero_image | image_url: width: 1200 }}"
    imagesrcset="{{ section.settings.hero_image | image_url: width: 600 }} 600w,
      {{ section.settings.hero_image | image_url: width: 1200 }} 1200w,
      {{ section.settings.hero_image | image_url: width: 1800 }} 1800w"
    imagesizes="100vw"
    fetchpriority="high">
{%- endif -%}
```

## Fix 5 — Responsive Product Images with WebP

```liquid
{%- for media in product.media -%}
  {%- if media.media_type == 'image' -%}
    <picture>
      <source
        srcset="{{ media | image_url: width: 400, format: 'webp' }} 400w,
                {{ media | image_url: width: 800, format: 'webp' }} 800w,
                {{ media | image_url: width: 1200, format: 'webp' }} 1200w"
        type="image/webp"
        sizes="(max-width: 768px) 100vw, 50vw">
      <img
        src="{{ media | image_url: width: 800 }}"
        srcset="{{ media | image_url: width: 400 }} 400w,
                {{ media | image_url: width: 800 }} 800w,
                {{ media | image_url: width: 1200 }} 1200w"
        sizes="(max-width: 768px) 100vw, 50vw"
        alt="{{ media.alt | escape }}"
        width="{{ media.width }}"
        height="{{ media.height }}"
        {% if forloop.first %}loading="eager" fetchpriority="high"
        {% else %}loading="lazy"{% endif %}>
    </picture>
  {%- endif -%}
{%- endfor -%}
```

## Fix 6 — BreadcrumbList Schema

```liquid
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "{{ shop.url }}"
    }
    {% if collection %}
    ,{
      "@type": "ListItem",
      "position": 2,
      "name": {{ collection.title | json }},
      "item": "{{ shop.url }}{{ collection.url }}"
    }
    {% endif %}
    {% if product %}
    ,{
      "@type": "ListItem",
      "position": {% if collection %}3{% else %}2{% endif %},
      "name": {{ product.title | json }},
      "item": "{{ shop.url }}{{ product.url }}"
    }
    {% endif %}
  ]
}
</script>
```

## Fix 7 — Pagination Meta Tags

```liquid
{% if paginate.previous %}
  <link rel="prev" href="{{ paginate.previous.url }}">
{% endif %}
{% if paginate.next %}
  <link rel="next" href="{{ paginate.next.url }}">
{% endif %}
```

## Fix 8 — noindex for Search, Account, Cart Pages

In theme.liquid inside `<head>`:
```liquid
{% if request.page_type == 'search' or request.page_type == 'cart' or request.page_type == 'customers/account' %}
  <meta name="robots" content="noindex,follow">
{% endif %}
```

## Fix 9 — OG Tags for Products

```liquid
<meta property="og:type" content="product">
<meta property="og:title" content="{{ product.title }} | {{ shop.name }}">
<meta property="og:description" content="{{ product.description | strip_html | truncate: 155 }}">
<meta property="og:image" content="{{ product.featured_image | image_url: width: 1200 }}">
<meta property="og:url" content="{{ canonical_url }}">
<meta property="og:site_name" content="{{ shop.name }}">
<meta property="product:price:amount" content="{{ product.price | money_without_currency }}">
<meta property="product:price:currency" content="{{ cart.currency.iso_code }}">
```

## Fix 10 — LocalBusiness Schema on Contact/About Page

```liquid
{% if page.handle == 'contact' or page.handle == 'about' %}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "JewelryStore",
  "name": {{ shop.name | json }},
  "url": "{{ shop.url }}",
  "telephone": "+1XXXXXXXXXX",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "YOUR STREET ADDRESS",
    "addressLocality": "Edmonton",
    "addressRegion": "AB",
    "postalCode": "YOUR POSTAL CODE",
    "addressCountry": "CA"
  }
}
</script>
{% endif %}
```

---

*JewelSEO v1.1.0 — reference file*
