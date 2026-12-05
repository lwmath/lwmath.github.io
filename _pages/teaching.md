---
layout: archive
title: "Teaching"
permalink: /teaching/
author_profile: true
---

<div class="teaching-page">
  <nav class="teaching-jump" aria-label="Teaching roles">
    {% for section in site.data.teaching %}
      <a href="#{{ section.id }}">{{ section.title }}</a>
    {% endfor %}
  </nav>

  {% for section in site.data.teaching %}
    <section class="teaching-role">
      <h2 id="{{ section.id }}">{{ section.title }}</h2>
      {% for course in section.courses %}
        <article class="teaching-course"{% if course.anchor %} id="{{ course.anchor }}"{% endif %}>
          <div class="teaching-course-heading">
            <h3>{{ course.title }}</h3>
            <span class="teaching-term">{{ course.term }}</span>
          </div>
          {% if course.primary %}
            <a class="teaching-primary" href="{{ course.primary.url | relative_url }}">{{ course.primary.label }}</a>
          {% endif %}
          {% if course.materials %}
            <details class="teaching-materials">
              <summary aria-label="Course materials for {{ course.title | escape }}, {{ course.term }}">Course materials</summary>
              {% for group in course.materials %}
                <div class="teaching-material-group">
                  <h4>{{ group.title }}</h4>
                  <ul>
                    {% for link in group.links %}
                      <li><a href="{{ link.url | relative_url }}">{{ link.label }}</a></li>
                    {% endfor %}
                  </ul>
                </div>
              {% endfor %}
            </details>
          {% endif %}
        </article>
      {% endfor %}
    </section>
  {% endfor %}
</div>
