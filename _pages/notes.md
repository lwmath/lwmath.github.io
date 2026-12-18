---
layout: archive
title: "Notes"
permalink: /notes/
author_profile: true
---

{% for group in site.data.notes %}
<section class="academic-list">
  <h2>{{ group.title }}</h2>
  <ul>
    {% for item in group.entries %}
      <li class="profile-row">
        <span>{{ item.title | escape }}{% if item.note %} <em>{{ item.note }}</em>{% endif %}</span>
        <span class="publication-links">
          {% for file in item.files %}
            <a href="{{ file.url | relative_url }}" aria-label="{{ file.label }} — {{ item.title | escape }}">{{ file.label }}</a>
          {% endfor %}
        </span>
      </li>
    {% endfor %}
  </ul>
</section>
{% endfor %}
