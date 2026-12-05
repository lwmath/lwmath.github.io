---
layout: archive
title: "Sitemap"
permalink: /sitemap/
author_profile: true
---

<ul>
  <li><a href="{{ '/' | relative_url }}">Home</a></li>
  {% for link in site.data.navigation.main %}
    <li><a href="{{ link.url | relative_url }}">{{ link.title | strip_html | escape }}</a></li>
  {% endfor %}
</ul>

[XML sitemap]({{ '/sitemap.xml' | relative_url }})
