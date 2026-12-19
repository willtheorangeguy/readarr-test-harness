from client import *
import sqlite3

db = sqlite3.connect('/config/'+APP+('3' if APP=='whisparr' else '')+'.db')
def add(table, **row):
    sql = f"INSERT INTO {table} ({','.join(row)}) VALUES ({','.join('?' for _ in row)})"
    return db.execute(sql,list(row.values())).lastrowid

profile = int((exchange/'profile').read_text())
title = 'Quartz Meadow'
folder = '/data/library/'+title
now = '2024-01-01 00:00:00'
metadata=int((exchange/'metadata').read_text())
import zipfile
from xml.etree import ElementTree
path=Path(folder)/'Amber Valley.epub'
path.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(path,'w') as z:
    z.writestr('mimetype','application/epub+zip')
    z.writestr('META-INF/container.xml','<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    z.writestr('book.opf','''<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id">
    <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="id">urn:uuid:11111111-2222-4333-8444-555555555555</dc:identifier>
    <dc:title>Amber Valley</dc:title><dc:creator>Quartz Meadow</dc:creator><dc:language>en</dc:language>
    <meta property="dcterms:modified">2024-01-01T00:00:00Z</meta></metadata>
    <manifest><item id="page" href="page.xhtml" media-type="application/xhtml+xml" properties="nav"/></manifest>
    <spine><itemref idref="page"/></spine></package>''')
    z.writestr('page.xhtml','''<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
    <head><title>Amber Valley</title></head><body><nav epub:type="toc"><ol><li><a href="#start">Morning</a></li></ol></nav>
    <p id="start">The valley glowed at sunrise.</p></body></html>''')
with zipfile.ZipFile(path) as z:
    assert not z.testzip()
    for entry in z.namelist()[1:]:
        ElementTree.fromstring(z.read(entry))
if not db.execute('SELECT 1 FROM Authors').fetchone():
    a=add('AuthorMetadata',ForeignAuthorId='990001',TitleSlug='990001',Name=title,Status=1,
          Images='[]',Links='[]',Genres='[]',Ratings='{}',Aliases='[]',SortName=title,
          NameLastFirst=title,SortNameLastFirst=title)
    add('Authors',CleanName='quartzmeadow',Path=folder,Monitored=1,QualityProfileId=profile,
        Tags='[]',Added=now,MetadataProfileId=metadata,AuthorMetadataId=a,MonitorNewItems=0)
    b=add('Books',AuthorMetadataId=a,ForeignBookId='990002',TitleSlug='990002',Title='Amber Valley',
          CleanTitle='ambervalley',Monitored=1,AnyEditionOk=1,RelatedBooks='[]',Added=now,
          Links='[]',Genres='[]',Ratings='{}',ReleaseDate=now)
    e=add('Editions',BookId=b,ForeignEditionId='990003',Title='Amber Valley',TitleSlug='990003',
          Language='eng',Format='ebook',IsEbook=1,Images='[]',Links='[]',Ratings='{}',Monitored=1,ManualAdd=1)
    add('BookFiles',EditionId=e,CalibreId=0,Quality='{"quality":1}',Size=path.stat().st_size,
        DateAdded=now,Modified=now,Path=str(path),Part=1)
db.commit()
