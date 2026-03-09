{% extends "base.html" %}
{% load wagtailcore_tags %}

{% block content %}
<section class="page-hero">
    <div class="container narrow">
        <span class="eyebrow">Writing</span>
        <h1>{{ page.title }}</h1>
        <div class="prose">{{ page.intro|richtext }}</div>
    </div>
</section>
<section class="section">
    <div class="container narrow">
        {% for post in posts %}
            <article class="list-card">
                <p class="muted">{{ post.date }}</p>
                <h2><a href="{{ post.url }}">{{ post.title }}</a></h2>
                <p>{{ post.summary }}</p>
            </article>
        {% empty %}
            <p>No blog posts yet.</p>
        {% endfor %}
    </div>
</section>
{% endblock %}
