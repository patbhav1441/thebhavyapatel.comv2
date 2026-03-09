from wagtail import blocks
from wagtail.embeds.blocks import EmbedBlock
from wagtail.images.blocks import ImageBlock


class HeroStatBlock(blocks.StructBlock):
    label = blocks.CharBlock(required=True)
    value = blocks.CharBlock(required=True)

    class Meta:
        icon = "plus"
        template = "pages/blocks/hero_stat.html"


class CalloutBlock(blocks.StructBlock):
    title = blocks.CharBlock(required=True)
    text = blocks.TextBlock(required=True)

    class Meta:
        icon = "placeholder"
        template = "pages/blocks/callout.html"


class ProjectHighlightBlock(blocks.StructBlock):
    title = blocks.CharBlock(required=True)
    summary = blocks.TextBlock(required=True)
    link_text = blocks.CharBlock(default="Learn more")
    link_url = blocks.URLBlock(required=False)

    class Meta:
        icon = "link"
        template = "pages/blocks/project_highlight.html"


class CommonContentBlock(blocks.StreamBlock):
    heading = blocks.CharBlock(form_classname="title", icon="title", template="pages/blocks/heading.html")
    paragraph = blocks.RichTextBlock(icon="pilcrow")
    image = ImageBlock(template="pages/blocks/image.html")
    quote = blocks.BlockQuoteBlock(template="pages/blocks/quote.html")
    video = EmbedBlock(help_text="Paste a YouTube or Vimeo URL.")
    callout = CalloutBlock()
    stat = HeroStatBlock()
    project_card = ProjectHighlightBlock()

    class Meta:
        icon = "doc-full"
        label = "Content blocks"
