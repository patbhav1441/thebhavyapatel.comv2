{% extends "base.html" %}
{% load wagtailcore_tags wagtailimages_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <p class="muted">{{ page.date }}</p>
        <h1>{{ page.title }}</h1>
        <p class="hero-subtitle">{{ page.summary }}</p>
        {% if page.hero_image %}
            {% image page.hero_image width-1200 as img %}
            <img class="hero-image" src="{{ img.url }}" alt="{{ img.alt }}">
        {% endif %}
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
