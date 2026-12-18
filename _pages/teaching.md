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
          {% assign course_id = course.title | append: '-' | append: course.term | slugify %}
          {% assign course_id = course.anchor | default: course_id %}
          <article class="teaching-course" id="{{ course_id }}">
            <div class="teaching-course-info">
              <h3><a href="#{{ course_id }}">{{ course.title }}</a></h3>
              <p class="teaching-term">{{ course.term }}</p>
            </div>

            {% if course.primary or course.materials %}
              <div class="teaching-resources">
                {% if course.primary %}
                  <a class="teaching-primary" href="{{ course.primary.url | relative_url }}">{{ course.primary.label }}</a>
                {% endif %}
                {% if course.materials %}
                  <div class="teaching-materials">
                    {% for group in course.materials %}
                      {% capture material_links %}
                        <ul>
                          {% for link in group.links %}
                            <li><a href="{{ link.url | relative_url }}">{{ link.label }}</a></li>
                          {% endfor %}
                        </ul>
                      {% endcapture %}
                      {% if group.links.size > 3 %}
                        <details class="teaching-fold">
                          <summary>{{ group.title }} ({{ group.links.size }})</summary>
                          {{ material_links }}
                        </details>
                      {% else %}
                        <div class="teaching-material-group">
                          <strong>{{ group.title }}</strong>
                          {{ material_links }}
                        </div>
                      {% endif %}
                    {% endfor %}
                  </div>
                {% endif %}
              </div>
            {% endif %}
          </article>
        {% endfor %}
      </div>
    </section>
  {% endfor %}
</div>
