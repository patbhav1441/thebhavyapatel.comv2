from django.core.management.base import BaseCommand
from wagtail.models import Page, Site

from pages.models import AboutPage, BlogIndexPage, BlogPage, ContactPage, HomePage, ProjectIndexPage, ProjectPage
from sitecore.models import SiteSettings, Testimonial


class Command(BaseCommand):
    help = "Creates starter portfolio content so the site is not empty."

    def handle(self, *args, **options):
        root = Page.get_first_root_node()
        home = HomePage.objects.first()

        if not home:
            home = HomePage(
                title="Home",
                slug="home",
                hero_title="Bhavya Patel",
                hero_subtitle="I build across AI, research, finance, hardware, and systems. This site is my public operating system.",
                intro="<p>Use this homepage to show outcomes, not just interests. Replace vague phrases with proof, context, and visible momentum.</p>",
                body=[
                    ("stat", {"label": "Leadership roles", "value": "5+"}),
                    ("stat", {"label": "Research areas", "value": "AI • Quantum • Cyber"}),
                    ("stat", {"label": "Core themes", "value": "Build • Teach • Ship"}),
                    ("callout", {"title": "What this site should do", "text": "Convince a recruiter, professor, investor, or collaborator that you are already doing the work, not just talking about it."}),
                ],
            )
            root.add_child(instance=home)
            home.save_revision().publish()
            self.stdout.write(self.style.SUCCESS("Created Home page"))

        site, _ = Site.objects.get_or_create(hostname="localhost", defaults={"root_page": home, "site_name": "Bhavya Patel Portfolio"})
        site.root_page = home
        site.site_name = "Bhavya Patel Portfolio"
        site.save()

        settings = SiteSettings.for_site(site)
        settings.site_title = "Bhavya Patel"
        settings.tagline = "Student builder working across AI, research, hardware, and finance."
        settings.email = "bhavya@example.com"
        settings.github_url = "https://github.com/your-username"
        settings.linkedin_url = "https://www.linkedin.com/in/your-handle/"
        settings.location = "Atlanta, GA"
        settings.save()

        if not AboutPage.objects.child_of(home).exists():
            about = AboutPage(
                title="About",
                slug="about",
                lead="Tell the story behind the work.",
                body=[
                    ("heading", "How to write this page"),
                    ("paragraph", "<p>Focus on pattern and direction. What do you keep building? What problem spaces keep pulling you in? Why do people trust you with leadership or execution?</p>"),
                ],
            )
            home.add_child(instance=about)
            about.save_revision().publish()

        if not ProjectIndexPage.objects.child_of(home).exists():
            projects = ProjectIndexPage(title="Projects", slug="projects", intro="<p>Show the projects that best prove range, initiative, and technical ownership.</p>")
            home.add_child(instance=projects)
            projects.save_revision().publish()
            sample_project = ProjectPage(
                title="Agentic AI on Edge Hardware",
                slug="agentic-ai-on-edge-hardware",
                short_description="A local-first assistant architecture distributed across Jetson and Raspberry Pi devices.",
                status="In progress",
                tech_stack="Python, Docker, LLMs, Raspberry Pi, Jetson",
                github_url="https://github.com/your-username/your-repo",
                body=[
                    ("heading", "What problem it solves"),
                    ("paragraph", "<p>This project explores how to run a useful agentic assistant across low-cost edge devices while balancing speed, cost, privacy, and reliability.</p>"),
                    ("heading", "What you should write here"),
                    ("paragraph", "<p>Explain the architecture, tradeoffs, constraints, and what you learned. A good project page reads like an engineering memo, not a vague class reflection.</p>"),
                ],
            )
            projects.add_child(instance=sample_project)
            sample_project.save_revision().publish()

        if not BlogIndexPage.objects.child_of(home).exists():
            blog = BlogIndexPage(title="Blog", slug="blog", intro="<p>Use the blog to think in public. Write about decisions, failures, experiments, and frameworks.</p>")
            home.add_child(instance=blog)
            blog.save_revision().publish()
            sample_post = BlogPage(
                title="How I Decide Whether a Project Belongs on My Website",
                slug="how-i-decide-whether-a-project-belongs-on-my-website",
                date="2026-03-08",
                summary="A framework for choosing which projects deserve front-page attention and which should stay buried in GitHub.",
                body=[
                    ("paragraph", "<p>The point of a website is not to dump everything you have done. It is to shape perception. Strong projects are clear, relevant, and easy to explain.</p>"),
                    ("paragraph", "<p>When you write blog posts, think like a builder teaching another builder. Use specifics. Show your constraints. Explain what changed your mind.</p>"),
                ],
            )
            blog.add_child(instance=sample_post)
            sample_post.save_revision().publish()

        if not ContactPage.objects.child_of(home).exists():
            contact = ContactPage(
                title="Contact",
                slug="contact",
                intro="<p>Invite specific conversations: research, internships, startup collaboration, student leadership, or technical consulting.</p>",
                email="bhavya@example.com",
            )
            home.add_child(instance=contact)
            contact.save_revision().publish()

        if not Testimonial.objects.exists():
            Testimonial.objects.create(
                name="Professor Example",
                role="Faculty Mentor",
                organization="KSU",
                quote="Bhavya combines technical curiosity with unusual follow-through. He does not stop at ideas. He keeps shipping until the idea becomes real.",
                featured=True,
                sort_order=1,
            )
            Testimonial.objects.create(
                name="Team Lead Example",
                role="Research Lead",
                organization="VIP Program",
                quote="He takes ownership quickly and communicates the why behind the work, not just the mechanics.",
                featured=True,
                sort_order=2,
            )

        self.stdout.write(self.style.SUCCESS("Starter content is ready."))
