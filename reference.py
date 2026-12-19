from client import *
d=json.loads(manifest.read_text())
book,=[b for b in api('book?authorId='+str(d['author'])) if b['id']==d['book']]
api('book/monitor',dict(bookIds=[book['id']],monitored=False),'PUT')
