{% extends "base.html" %}
{% load wagtailcore_tags wagtailimages_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <p class="muted">{{ page.status }}</p>
        <h1>{{ page.title }}</h1>
        <p class="hero-subtitle">{{ page.short_description }}</p>
        <div class="button-row">
            {% if page.github_url %}<a class="button button-secondary" href="{{ page.github_url }}">GitHub</a>{% endif %}
            {% if page.live_url %}<a class="button button-primary" href="{{ page.live_url }}">Live demo</a>{% endif %}
        </div>
        {% if page.hero_image %}
            {% image page.hero_image width-1200 as img %}
            <img class="hero-image" src="{{ img.url }}" alt="{{ img.alt }}">
        {% endif %}
    </div>
</section>
<section class="section">
    <div class="container narrow prose">
        <p><strong>Tech stack:</strong> {{ page.tech_stack }}</p>
        {% for block in page.body %}
            {% include_block block %}
        {% endfor %}
    </div>
</section>
{% endblock %}
