from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph


_STYLES = {
    'name': ParagraphStyle('Name', fontName='Helvetica-Bold', fontSize=18,
                           leading=21, alignment=TA_CENTER, spaceAfter=4),
    'contact': ParagraphStyle('Contact', fontName='Helvetica', fontSize=10,
                              leading=12, alignment=TA_CENTER, spaceAfter=5),
    'section': ParagraphStyle('Section', fontName='Helvetica-Bold', fontSize=12,
                              leading=14, spaceBefore=5, spaceAfter=3,
                              keepWithNext=True),
    'body': ParagraphStyle('Body', fontName='Helvetica', fontSize=10,
                           leading=11.5, spaceAfter=1.5),
    'role': ParagraphStyle('Role', fontName='Helvetica', fontSize=10,
                           leading=12, spaceBefore=4, spaceAfter=3,
                           keepWithNext=True),
    'project': ParagraphStyle('Project', fontName='Helvetica-Bold', fontSize=10,
                              leading=12, spaceBefore=3, spaceAfter=2, textColor='#374151', keepWithNext=True),
    'bullet': ParagraphStyle('Bullet', fontName='Helvetica', fontSize=10,
                             leading=11.5, leftIndent=12, firstLineIndent=0,
                             bulletIndent=0, bulletFontName='Helvetica',
                             bulletFontSize=9, spaceAfter=1),
}


def paragraph(text: str, style: str = 'body') -> Paragraph:
    return Paragraph(text, _STYLES[style])


def bullets(*items: str) -> list[Paragraph]:
    bullet_list = []
    for item in items:
        bullet_list.append(Paragraph(item, _STYLES['bullet'], bulletText='•'))
    return bullet_list


def section(title: str) -> Paragraph:
    return paragraph(title, 'section')


def role(title: str, organization: str, dates: str | None = None) -> Paragraph:
    date_str = f" | {dates}" if dates else ""
    return paragraph(f'<b>{title}</b> | {organization}{date_str}', 'role')

