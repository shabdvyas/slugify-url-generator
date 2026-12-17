"""Slugify URL generator."""
import re,unicodedata
STOP={"the","a","an","and","or","of","to","in","for","on"}
def slugify(title,max_len=60,drop_stop=False):
    text=unicodedata.normalize("NFKD",title).encode("ascii","ignore").decode().lower()
    words=re.findall(r"[a-z0-9]+",text)
    if drop_stop: words=[w for w in words if w not in STOP] or words
    slug="-".join(words)
    if len(slug)>max_len: slug=slug[:max_len].rsplit("-",1)[0]
    return slug or "untitled"
def unique_slug(title,existing):
    base=slugify(title); slug=base; n=2
    while slug in existing: slug=f"{base}-{n}"; n+=1
    return slug
def demo():
    titles=["Café Déjà Vu: AI Tools & Tricks!","The Ultimate Guide to Python in 2026","Hello   World -- Again!!"]
    seen=set()
    for t in titles:
        s=unique_slug(t,seen); seen.add(s); print(t,"->",s,"| no-stop:",slugify(t,drop_stop=True))
    print("Duplicate handled:",unique_slug(titles[0],seen))
if __name__=="__main__": demo()
