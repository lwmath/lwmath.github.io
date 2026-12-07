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
    <section class="teaching-role" aria-labelledby="{{ section.id }}">
      <h2 id="{{ section.id }}">{{ section.title }}</h2>
      <div class="teaching-courses">
        {% for course in section.courses %}
          <article class="teaching-course"{% if course.anchor %} id="{{ course.anchor }}"{% endif %}>
            <p class="teaching-term">{{ course.term }}</p>
            <div class="teaching-course-body">
              <h3>{{ course.title }}</h3>

              {% if course.primary or course.materials %}
                <div class="teaching-actions">
                  {% if course.primary %}
                    <a class="teaching-primary" href="{{ course.primary.url | relative_url }}">{{ course.primary.label }}</a>
                  {% endif %}
                  {% if course.materials %}
                    <details class="teaching-materials">
                      {% assign material_types = course.materials | map: "title" | join: " · " %}
                      <summary aria-label="{{ material_types | escape }} for {{ course.title | escape }}, {{ course.term }}">
                        <span class="teaching-disclosure-icon" aria-hidden="true"></span>
                        {{ material_types }}
                      </summary>
                      <div class="teaching-resources">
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
                      </div>
                    </details>
                  {% endif %}
                </div>
              {% endif %}
            </div>
          </article>
        {% endfor %}
      </div>
    </section>
  {% endfor %}
</div>
