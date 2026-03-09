{% extends "base.html" %}
{% load wagtailcore_tags wagtailimages_tags %}

{% block content %}
<section class="hero">
    <div class="container hero-grid">
        <div>
            <span class="eyebrow">Student builder • researcher • operator</span>
            <h1>{{ page.hero_title }}</h1>
            <p class="hero-subtitle">{{ page.hero_subtitle }}</p>
            <div class="button-row">
                <a class="button button-primary" href="/projects/">See projects</a>
                <a class="button button-secondary" href="/blog/">Read blog</a>
            </div>
        </div>
        <div class="glass-card">
            {{ page.intro|richtext }}
        </div>
    </div>
</section>

<section class="section">
    <div class="container stream-grid">
        {% for block in page.body %}
            {% include_block block %}
        {% endfor %}
    </div>
</section>

<section class="section soft">
    <div class="container">
        <div class="section-heading">
            <h2>Featured projects</h2>
            <a href="/projects/">View all</a>
        </div>
        <div class="card-grid three-up">
            {% for project in featured_projects %}
                <article class="card">
                    <p class="muted">{{ project.status }}</p>
                    <h3><a href="{{ project.url }}">{{ project.title }}</a></h3>
                    <p>{{ project.short_description }}</p>
                    <p class="muted">{{ project.tech_stack }}</p>
                </article>
            {% empty %}
                <p>Add project pages in Wagtail admin to populate this section.</p>
            {% endfor %}
        </div>
    </div>
</section>

<section class="section">
    <div class="container">
        <div class="section-heading">
            <h2>Featured writing</h2>
            <a href="/blog/">View all</a>
        </div>
        <div class="card-grid three-up">
            {% for post in featured_posts %}
                <article class="card">
                    <p class="muted">{{ post.date }}</p>
                    <h3><a href="{{ post.url }}">{{ post.title }}</a></h3>
                    <p>{{ post.summary }}</p>
                </article>
            {% empty %}
                <p>Add blog posts in Wagtail admin to populate this section.</p>
            {% endfor %}
        </div>
    </div>
</section>

<section class="section soft">
    <div class="container">
        <div class="section-heading">
            <h2>Testimonials</h2>
            <p class="muted">Use these only when they are real, specific, and earned.</p>
        </div>
        <div class="card-grid three-up">
            {% for item in testimonials %}
                <article class="card">
                    <p>“{{ item.quote }}”</p>
                    <p class="muted"><strong>{{ item.name }}</strong>{% if item.role %}, {{ item.role }}{% endif %}{% if item.organization %} at {{ item.organization }}{% endif %}</p>
                </article>
            {% empty %}
                <p>Add testimonial snippets in admin and mark them featured.</p>
            {% endfor %}
        </div>
    </div>
</section>
{% endblock %}
