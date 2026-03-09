{% extends "base.html" %}
{% load wagtailcore_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <span class="eyebrow">Contact</span>
        <h1>{{ page.title }}</h1>
        <div class="prose">{{ page.intro|richtext }}</div>
        <div class="button-row">
            {% if page.email %}<a class="button button-primary" href="mailto:{{ page.email }}">Email me</a>{% endif %}
            {% if page.calendar_url %}<a class="button button-secondary" href="{{ page.calendar_url }}">Book time</a>{% endif %}
        </div>
    </div>
</section>
{% endblock %}
