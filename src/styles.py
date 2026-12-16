from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle

STYLES = {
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

