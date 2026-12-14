"""Render the educational Markdown files into printable notes."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from pathlib import Path
from textwrap import shorten

for file in ('Guide','Interview'):
    path=Path('documentation')/file
    c=Canvas(str(path.with_suffix('.pdf')),pagesize=(612,792))
    num=0
    def notes():
        if file=='Guide' and y>145:
            label(48,y-12,'WORKING NOTES     /     Explain the result in your own words',9,True,'#007C78')
            c.setStrokeColor(HexColor('#D2E4E4'))
            for line in range(int(y)-48,48,-29):
                c.line(48,line,564,line)
    def label(x,y,s,size=10.9,bold=False,color='#1A354B'):
        c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
        c.setFillColor(HexColor(color))
        c.drawString(x,y,s)
    def start():
        global num,y
        if num:
            notes()
            c.showPage()
        num+=1
        label(48,748,'ROTATION CURVES     /     '+file.upper()+'                                      SPARC    •    '+str(num).zfill(2),10,True,'#007C78')
        c.setStrokeColor(HexColor('#8ABAB7'))
        c.line(48,734,564,734)
        y=702
    start()
    for block in path.with_suffix('.md').read_text(encoding='utf8').strip().split('\n\n'):
        if block.startswith('#'):
            if y<190 or (file=='Guide' and block.startswith('##') and num>=1 and y<610):
                start()
            label(48,y,block.lstrip('# '),15 if block.startswith('##') else 23,True,'#007C78' if block.startswith('##') else '#163249')
            y-=33
        else:
            lines=simpleSplit(block,'Helvetica',10.9,512)
            if y-len(lines)*15<43:
                start()
            for l in lines:
                label(48,y,l)
                y-=15
            y-=12
    notes()
    c.save()
    print(file,num)
