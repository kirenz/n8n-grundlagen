# Erzeugt die Kursdecks aus decks.py; Grafiken stehen in includes/ (aus grafiken.py).
kopf=open('_kopf.txt').read()
KURS='n8n-Grundlagen'
def deck(name,title,teil,folien):
    s=f'---\ntitle: "{title}"\nsubtitle: "{KURS} · {teil}"\n'+kopf+f'    footer: "{KURS} | {title}"\n---\n'
    for i,(fid,titel,inc,notes) in enumerate(folien):
        s+=f'\n## {titel} {{#{fid} .assist-slide}}\n\n{{{{< include includes/{inc} >}}}}\n'
        s+=f'\n::: {{.notes}}\n{notes}\n:::\n'
    open(name+'.qmd','w').write(s)
