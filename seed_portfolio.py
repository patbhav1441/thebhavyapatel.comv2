{% extends "base.html" %}
{% load wagtailcore_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <span class="eyebrow">About</span>
        <h1>{{ page.title }}</h1>
        {% if page.lead %}<p class="hero-subtitle">{{ page.lead }}</p>{% endif %}
    </div>
</section>
<section class="section">
    <div class="container narrow prose">
        {% for block in page.body %}
            {% include_block block %}
        {% endfor %}
    </div>
</section>
{% endblock %}
