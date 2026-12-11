from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

output_path = r"C:\Users\Owner\Documents\cyber secutrity week 9\Week9_CaseStudy_ShrutiMalik.pdf"

doc = SimpleDocTemplate(
    output_path,
    pagesize=letter,
    rightMargin=1*inch,
    leftMargin=1*inch,
    topMargin=1*inch,
    bottomMargin=1*inch,
)

FONT = "Times-Roman"
FONT_BOLD = "Times-Bold"
SIZE = 12
LINE_SPACING = 24
PARA_INDENT = 0.5 * inch

styles = getSampleStyleSheet()

center_style = ParagraphStyle(
    "Center",
    fontName=FONT,
    fontSize=SIZE,
    leading=LINE_SPACING,
    alignment=TA_CENTER,
    spaceAfter=0,
)

body_style = ParagraphStyle(
    "Body",
    fontName=FONT,
    fontSize=SIZE,
    leading=LINE_SPACING,
    alignment=TA_JUSTIFY,
    firstLineIndent=PARA_INDENT,
    spaceAfter=0,
)

heading_style = ParagraphStyle(
    "Heading",
    fontName=FONT_BOLD,
    fontSize=SIZE,
    leading=LINE_SPACING,
    alignment=TA_CENTER,
    spaceAfter=0,
)

ref_style = ParagraphStyle(
    "Reference",
    fontName=FONT,
    fontSize=SIZE,
    leading=LINE_SPACING,
    alignment=TA_LEFT,
    leftIndent=PARA_INDENT,
    firstLineIndent=-PARA_INDENT,
    spaceAfter=0,
)

story = []

def line(text, style=body_style):
    story.append(Paragraph(text, style))

def blank():
    story.append(Spacer(1, LINE_SPACING))

# ── Title Page ───────────────────────────────────────────────────────────────
blank()
blank()
blank()
blank()
line("Clearview AI: Facial Recognition, Privacy Rights,", center_style)
line("and AI Ethics in Cybersecurity", center_style)
blank()
line("Shruti Malik", center_style)
line("Capella University", center_style)
line("IAS5201: Artificial Intelligence in Cybersecurity", center_style)
line("Stuart McCubbrey", center_style)
line("December 11, 2026", center_style)

story.append(Spacer(1, 7*inch))

# ── Paper Title ──────────────────────────────────────────────────────────────
line("Clearview AI: Facial Recognition, Privacy Rights,", center_style)
line("and AI Ethics in Cybersecurity", center_style)
blank()

# ── Introduction ─────────────────────────────────────────────────────────────
line(
    "Artificial intelligence (AI) has dramatically expanded the capabilities of cybersecurity "
    "and law enforcement professionals, yet these advancements often outpace the legal and ethical "
    "frameworks designed to govern them. The case of Clearview AI exemplifies this tension. By "
    "deploying a facial recognition system built on billions of scraped images collected without "
    "individual consent, Clearview AI provoked an international legal and ethical reckoning that "
    "continues to reshape the regulation of AI-driven surveillance technologies.",
)
blank()

# ── Incident Summary ─────────────────────────────────────────────────────────
line("Incident Summary", heading_style)
blank()
line(
    "Clearview AI is a technology company founded in 2017 by Hoan Ton-That and Richard Schwartz. "
    "The company developed a facial recognition application that amassed a database of more than "
    "three billion images scraped from publicly accessible platforms including Facebook, Instagram, "
    "LinkedIn, Twitter, and millions of additional websites, without obtaining consent from "
    "individuals or platform operators (Hill, 2020). Clearview marketed this tool primarily to law "
    "enforcement agencies across the United States, claiming it could identify criminal suspects "
    "from crime scene footage within seconds. By early 2020, the company had reportedly provided "
    "its technology to over 600 law enforcement agencies, as well as to private entities and foreign "
    "governments (Harwell, 2020). The company\u2019s practices came to widespread public attention "
    "following a <i>New York Times</i> investigation in January 2020, which revealed the tool\u2019s "
    "unprecedented scope and the near-total absence of legal oversight governing its use in active "
    "criminal investigations.",
)
blank()

# ── Ethical and Legal Questions ───────────────────────────────────────────────
line("Ethical and Legal Questions Raised", heading_style)
blank()
line(
    "The Clearview AI case raised profound ethical and legal questions across multiple dimensions. "
    "First, the mass scraping of photographs without consent raised serious privacy concerns. "
    "Individuals whose images were harvested never agreed to have their biometric "
    "identifiers\u2014among the most sensitive categories of personal data\u2014compiled into a "
    "commercially searchable database accessible to third parties (Hill, 2020). This practice "
    "appeared to violate the terms of service of multiple platforms and, more critically, challenged "
    "constitutional expectations of anonymity in public spaces.",
)
blank()
line(
    "Second, deploying facial recognition in law enforcement surfaced significant concerns about "
    "algorithmic bias. Research published by the National Institute of Standards and Technology "
    "documented notable demographic performance disparities across a range of evaluated facial "
    "recognition algorithms, with false match and false non-match rates varying by both algorithm "
    "and demographic group (Grother et al., 2019). The degree of disparity varied considerably "
    "across systems, and top-performing algorithms showed smaller gaps; nevertheless, the findings "
    "underscored the risk that marginalized communities could face disproportionate misidentification "
    "and wrongful targeting when lower-performing systems are deployed. Third, the absence of "
    "regulatory oversight meant law enforcement agencies were using an unvalidated, commercially "
    "proprietary AI tool in consequential criminal investigations with no standardized procedures "
    "for auditing accuracy, challenging both due process rights and the integrity of prosecutions.",
)
blank()
line(
    "The primary legal challenge centered on the Illinois Biometric Information Privacy Act (BIPA), "
    "which prohibits the collection of biometric data without prior written consent. Multiple class "
    "action suits were filed under BIPA. In May 2022, Clearview settled with the American Civil "
    "Liberties Union and advocacy groups through an agreement restricting the company from selling "
    "its database to most private entities and limiting access for Illinois law enforcement "
    "(American Civil Liberties Union [ACLU], 2022). A separate class action settlement of "
    "approximately $51.75 million\u2014structured around an equity stake rather than a cash "
    "payout\u2014was finally approved in March 2025. Simultaneously, data protection authorities "
    "in Italy, France, Greece, and the United Kingdom issued fines and deletion orders under their "
    "respective frameworks, with the United Kingdom acting under its own UK GDPR following Brexit, "
    "marking the first coordinated multinational regulatory action against an AI surveillance company.",
)
blank()

# ── Outcome ───────────────────────────────────────────────────────────────────
line("Outcome and Resulting Changes", heading_style)
blank()
line(
    "The Clearview AI controversy generated significant legislative, regulatory, and industry-level "
    "responses. Several jurisdictions, including San Francisco, Boston, and Portland, enacted bans or "
    "moratoriums on government facial recognition use. The BIPA settlements established a precedent "
    "that commercially collected biometric data carries concrete legal liability, incentivizing "
    "technology firms to adopt more rigorous consent architectures. Law enforcement agencies began "
    "revisiting internal policies on the procurement of third-party AI tools, and academic "
    "researchers intensified calls for mandatory algorithmic impact assessments and bias audits "
    "before deployment in criminal justice contexts (Grother et al., 2019).",
)
blank()
line(
    "The incident also elevated the concept of \u201csurveillance capitalism\u201d as a distinct "
    "cybersecurity risk category, recognizing that unchecked commercial AI development can undermine "
    "civil liberties at scale. At the federal level, the case accelerated congressional discussions "
    "around comprehensive biometric privacy legislation and contributed to broader conversations "
    "about the adequacy of existing frameworks for governing AI. Leading AI research organizations "
    "have since advocated for structured safety commitments; for example, Anthropic\u2019s "
    "Responsible Scaling Policy outlines binding internal standards that tie the deployment of "
    "increasingly capable AI systems to demonstrated safety evaluations, reflecting the kind of "
    "proactive governance that the Clearview AI incident revealed to be absent in commercial "
    "AI deployment (Anthropic, 2023).",
)
blank()

# ── Conclusion ────────────────────────────────────────────────────────────────
line("Conclusion", heading_style)
blank()
line(
    "The Clearview AI case remains a landmark illustration of the ethical and legal risks inherent "
    "in deploying AI-powered cybersecurity tools without adequate governance. It demonstrated that "
    "technological capability must be matched by legal accountability, robust bias testing, and "
    "meaningful consent frameworks to ensure that AI serves the public interest rather than "
    "eroding it.",
)
blank()

# ── References ────────────────────────────────────────────────────────────────
line("References", heading_style)
blank()
line(
    "American Civil Liberties Union. (2022, May 9). <i>ACLU settlement with Clearview AI imposes "
    "unprecedented restrictions on the sale and use of facial recognition technology</i>. "
    "https://www.aclu.org/press-releases/aclu-settlement-clearview-ai-imposes-unprecedented"
    "-restrictions-sale-and-use-facial",
    ref_style,
)
blank()
line(
    "Anthropic. (2023). <i>Anthropic\u2019s responsible scaling policy</i>. "
    "https://www.anthropic.com/news/anthropics-responsible-scaling-policy",
    ref_style,
)
blank()
line(
    "Grother, P., Ngan, M., &amp; Hanaoka, K. (2019). <i>Face recognition vendor test (FRVT) "
    "part 3: Demographic effects</i> (NIST IR 8280). National Institute of Standards and Technology. "
    "https://doi.org/10.6028/NIST.IR.8280",
    ref_style,
)
blank()
line(
    "Harwell, D. (2020, February 26). Thousands of police agencies around the world have used "
    "controversial facial recognition tool, Clearview AI says. <i>The Washington Post</i>. "
    "https://www.washingtonpost.com/technology/2020/02/26/clearview-ai-police/",
    ref_style,
)
blank()
line(
    "Hill, K. (2020, January 18). The secretive company that might end privacy as we know it. "
    "<i>The New York Times</i>. "
    "https://www.nytimes.com/2020/01/18/technology/clearview-privacy-facial-recognition.html",
    ref_style,
)

doc.build(story)
print(f"PDF written to: {output_path}")
