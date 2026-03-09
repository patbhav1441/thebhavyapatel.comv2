from django.db import models
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.snippets.models import register_snippet
from wagtail.search import index


@register_snippet
class Testimonial(index.Indexed, models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True)
    organization = models.CharField(max_length=120, blank=True)
    quote = models.TextField()
    featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    panels = [
        FieldPanel("name"),
        FieldPanel("role"),
        FieldPanel("organization"),
        FieldPanel("quote"),
        MultiFieldPanel([
            FieldPanel("featured"),
            FieldPanel("sort_order"),
        ], heading="Display"),
    ]

    search_fields = [
        index.SearchField("name"),
        index.SearchField("organization"),
        index.SearchField("quote"),
    ]

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return f"{self.name} | {self.organization}" if self.organization else self.name


@register_setting
class SiteSettings(BaseSiteSetting):
    site_title = models.CharField(max_length=120, default="Bhavya Patel")
    tagline = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    resume_url = models.URLField(blank=True)

    panels = [
        FieldPanel("site_title"),
        FieldPanel("tagline"),
        FieldPanel("email"),
        FieldPanel("location"),
        FieldPanel("github_url"),
        FieldPanel("linkedin_url"),
        FieldPanel("resume_url"),
    ]
