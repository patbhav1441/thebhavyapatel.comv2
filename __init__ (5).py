{% extends "base.html" %}
{% load wagtailcore_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <span class="eyebrow">Builds</span>
        <h1>{{ page.title }}</h1>
        <div class="prose">{{ page.intro|richtext }}</div>
    </div>
</section>
<section class="section">
    <div class="container card-grid three-up">
        {% for project in projects %}
            <article class="card">
                <p class="muted">{{ project.status }}</p>
                <h2><a href="{{ project.url }}">{{ project.title }}</a></h2>
                <p>{{ project.short_description }}</p>
                <p class="muted">{{ project.tech_stack }}</p>
            </article>
        {% empty %}
            <p>No projects yet.</p>
        {% endfor %}
    </div>
</section>
{% endblock %}
