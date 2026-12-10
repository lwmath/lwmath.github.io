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
            <div class="teaching-course-info">
              <h3>{{ course.title }}</h3>
              <p class="teaching-term">{{ course.term }}</p>
            </div>

            {% if course.primary or course.materials %}
              <div class="teaching-resources">
                {% if course.primary %}
                  <a class="teaching-primary" href="{{ course.primary.url | relative_url }}">{{ course.primary.label }}</a>
                {% endif %}
                {% if course.materials %}
                  <dl class="teaching-materials">
                    {% for group in course.materials %}
                      <div class="teaching-material-group">
                        <dt>{{ group.title }}</dt>
                        <dd>
                          <ul>
                            {% for link in group.links %}
                              <li><a href="{{ link.url | relative_url }}">{{ link.label }}</a></li>
                            {% endfor %}
                          </ul>
                        </dd>
                      </div>
                    {% endfor %}
                  </dl>
                {% endif %}
              </div>
            {% endif %}
          </article>
        {% endfor %}
      </div>
    </section>
  {% endfor %}
</div>
