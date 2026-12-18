---
layout: archive
title: "Resources"
permalink: /others/
author_profile: true
---

{% for group in site.data.resources %}
<section class="academic-list">
  <h2>{{ group.title }}</h2>
  <ul>
    {% for item in group.entries %}
      <li class="profile-row">
        <a href="{{ item.url | relative_url | escape }}">{{ item.title | escape }}{% if item.pdf %} (PDF){% endif %}</a>
      </li>
    {% endfor %}
  </ul>
</section>
{% endfor %}
