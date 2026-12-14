{% assign intro = site.pages | where: "path", "index.md" | first %}
{% assign resources = site.pages | where: "path", "reference.md" | first %}
{% assign setup = site.pages | where: "path", "setup.md" | first %}

{{ intro.content }}

<h2 id="resources">{{ resources.title | escape }}</h2>

{{ resources.content }}

<h2 id="setup">{{ setup.title | escape }}</h2>

{{ setup.content }}

{% for episode in site.episodes %}
<hr />

<h2 id="{{ episode.slug }}">{{ episode.title | escape }}</h2>

{{ episode.content }}

{% endfor %}
