import io, re
from pathlib import Path
from app.core.config import settings

SECTION_RE=re.compile(r'(?m)^(\d{1,2})\.\s+([^\n]+)')
ROW_RE=re.compile(r'^\s*(\d{1,3})\s+(B2B|B2C|CDNR|CDNUR|EXP|CREDIT|AMEND(?:MENT)?)\s+(.+)$',re.I)

def extract_document(doc):
    data=(Path(settings.storage_root)/doc.storage_key).read_bytes()
    if doc.mime_type=="application/pdf":
        import fitz
        pdf=fitz.open(stream=data,filetype="pdf"); out=[]
        for i,page in enumerate(pdf):
            text=page.get_text("text",sort=True).strip(); method="pymupdf"
            if len(text)<20:
                pix=page.get_pixmap(matrix=fitz.Matrix(2.5,2.5),alpha=False); text=_ocr(pix.tobytes("png")); method="tesseract"
            out.append((i+1,text,method))
        return out
    return [(1,_ocr(data),"tesseract")]

def _ocr(data):
    from PIL import Image, ImageOps, ImageFilter
    import pytesseract
    img=Image.open(io.BytesIO(data)); img=ImageOps.exif_transpose(img).convert("L"); img=ImageOps.autocontrast(img); img=img.filter(ImageFilter.SHARPEN)
    return pytesseract.image_to_string(img,config="--psm 6").strip()

def detect_parent_section(text):
    m=SECTION_RE.search(text or "")
    return f"{m.group(1)}. {m.group(2).strip()}" if m else None

def chunks(text,size=1200,overlap=180):
    """Clause/paragraph-aware chunks. Keeps headings with nearby evidence."""
    raw=(text or "").replace("\r","")
    paras=[re.sub(r"\s+"," ",p).strip() for p in re.split(r"\n\s*\n",raw) if p.strip()]
    if not paras: return []
    out=[]; buf=""
    for p in paras:
        if len(buf)+len(p)+2<=size: buf=(buf+"\n\n"+p).strip(); continue
        if buf: out.append(buf)
        if len(p)<=size: buf=p; continue
        start=0
        while start<len(p):
            end=min(len(p),start+size); out.append(p[start:end])
            if end==len(p): break
            start=max(start+1,end-overlap)
        buf=""
    if buf: out.append(buf)
    return out

def extract_register_rows(text,page_number):
    """Generic GST-style print-export row detector. Never collapses repeated document numbers."""
    rows=[]
    for line in (text or "").splitlines():
        m=ROW_RE.match(line)
        if m:
            rows.append({"row_number":int(m.group(1)),"section":m.group(2).upper(),"raw_text":line.strip(),"page_number":page_number})
    return rows
