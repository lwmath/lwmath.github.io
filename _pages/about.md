---
permalink: /
title: "Academic Homepage"
layout: default
redirect_from: 
  - /about/
  - /about.html
---

<main class="academic-home" id="main">
  <div class="home-width">
    <section class="home-hero" aria-labelledby="home-name">
      <div class="home-intro">
        <div class="home-identity">
          <h1 id="home-name">Ling Wang <span lang="zh-Hans">汪铃</span></h1>
          <p class="home-affiliation">Postdoctoral researcher · Bocconi University, Milan</p>
        </div>

        <p class="home-bio">I work in <strong>geometric analysis and nonlinear PDEs</strong>, with interests in minimal surfaces and Monge–Ampère equations. At Bocconi University, I work with <a href="https://dec.unibocconi.eu/people/antonio-de-rosa">Antonio De Rosa</a>.</p>
        <p class="home-bio">I received my Ph.D. in mathematics from Peking University under the supervision of <a href="https://www.math.pku.edu.cn/jsdw/js_20180628175159671361/z_20180628175159671361/70482.htm">Bin Zhou</a>.</p>
        <details class="home-dissertation">
          <summary>Doctoral dissertation</summary>
          <p><cite>Monge-Ampère type fourth-order equations and applications</cite>. Defended on May 16, 2025.</p>
        </details>

        <div class="home-shortcuts">
          <span class="home-cv-download">
            <a class="home-cv" href="{{ '/files/CV_lw.pdf' | relative_url }}">CV (PDF)</a>
            <time class="home-cv-date" datetime="{{ site.data.profile.cv_updated | date: '%Y-%m' }}">({{ site.data.profile.cv_updated | date: "%B %Y" }})</time>
          </span>
          <a href="mailto:ling.wang@unibocconi.it">Email</a>
          <a href="{{ site.author.googlescholar | escape }}">Google Scholar</a>
          <a href="{{ site.author.orcid | escape }}">ORCID</a>
        </div>
      </div>
      <img class="home-portrait" src="{{ site.author.avatar | prepend: '/images/' | relative_url }}" alt="Ling Wang" width="1618" height="1080">
    </section>

    {% include selected-publications.html %}
    {% include upcoming-talks.html %}

    <section class="home-contact" aria-labelledby="home-contact-heading">
      <h2 id="home-contact-heading">Contact</h2>
      <span>Room 4-A2-FM02, Via Roentgen 1</span>
      <a href="mailto:ling.wang@unibocconi.it">ling.wang@unibocconi.it</a>
      <a href="mailto:{{ site.author.email | escape }}">{{ site.author.email }}</a>
      <a href="https://github.com/{{ site.author.github | escape }}">GitHub</a>
      <a href="{{ site.author.researchgate | escape }}">ResearchGate</a>
    </section>
    {% if site.data.profile.site_updated %}
      <p class="home-updated">Site last updated <time datetime="{{ site.data.profile.site_updated | escape }}">{{ site.data.profile.site_updated | date: "%B %-d, %Y" }}</time></p>
    {% endif %}
  </div>
</main>
