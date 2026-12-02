"""Presentation layer only. No model or engineering-rule changes."""
import html
import pandas as pd
import streamlit as st

PALETTE={"O":"#087f72","A":"#2673aa","B":"#ad6b12","C":"#c34b18","D":"#b42336","Hasarsız":"#087f72","Az hasarlı":"#2673aa","Orta hasarlı":"#ad6b12","Ağır hasarlı":"#c34b18","Acil yıktırılacak":"#b42336","Yıkık":"#762437"}
def esc(value): return html.escape(str(value),quote=True)

def apply_theme():
    st.markdown("""<style>
    .stApp {background:#f5f7fb;}
    [data-testid="stSidebar"] {background:#18283d;}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"], [data-testid="stSidebar"] label, [data-testid="stSidebar"] p {color:#e6edf6;}
    [data-testid="stSidebar"] hr {border-color:#405069;}
    .ce-brand {padding:1rem 0 1.3rem;border-bottom:1px solid #405069;display:flex;flex-direction:column;gap:.35rem;}
    .ce-brand span {color:#8dc8fa;font-size:.75rem;letter-spacing:.13em;font-weight:700;}
    .ce-brand strong {font-size:1.8rem;letter-spacing:-.04em;color:white;}
    .ce-brand small {font-size:.65rem;color:#b9c8d9;letter-spacing:.07em;}
    .block-container {max-width:1180px;padding-top:2.8rem;padding-bottom:3rem;}
    .ce-hero {background:#fff;border:1px solid #dce5ef;border-radius:16px;padding:1.4rem 1.65rem;margin:0 0 1.15rem;box-shadow:0 5px 20px #172a4510;}
    .ce-kicker {color:#245a8c;font-size:.73rem;letter-spacing:.12em;font-weight:750;margin-bottom:.35rem;}
    .ce-hero h1 {font-size:clamp(1.6rem,3vw,2.25rem);color:#17283f;letter-spacing:-.04em;padding:0;margin:0 0 .45rem;}
    .ce-hero p {color:#52657a;margin:0;font-size:.95rem;}
    .ce-step {display:flex;gap:.65rem;align-items:center;margin:1.1rem 0 .5rem;color:#18283d;font-size:1.08rem;font-weight:700;}
    .ce-step span {background:#e2edf9;color:#255d91;border-radius:8px;padding:.3rem .55rem;font-size:.76rem;}
    .ce-result {background:white;border:1px solid #dce5ef;border-left:6px solid var(--accent);border-radius:14px;padding:1.15rem 1.4rem;margin:.4rem 0 1rem;box-shadow:0 4px 15px #172a450c;}
    .ce-result small {color:#52657a;font-weight:650;font-size:.82rem;}
    .ce-result strong {display:block;font-size:clamp(1.45rem,3vw,2.15rem);letter-spacing:-.025em;color:var(--accent);margin:.25rem 0;}
    .ce-result p {color:#475a6e;margin:0;font-size:.9rem;overflow-wrap:anywhere;}
    .ce-path {border-left:2px solid #b5cce4;padding:.3rem 0 .3rem .85rem;margin:.25rem .25rem .25rem .5rem;}
    .ce-path b {display:block;color:#20364e;font-size:.89rem;}
    .ce-path span {color:#53677d;font-size:.83rem;overflow-wrap:anywhere;}
    [data-testid="stMetric"] {background:white;border:1px solid #dce5ef;border-radius:12px;padding:.85rem 1rem;}
    [data-testid="stExpander"] {background:white;border-radius:10px;}
    [data-testid="stFileUploaderDropzone"] {border:1px dashed #b7cbe2;border-radius:12px;}
    [data-testid="stImage"] img {object-fit:contain;max-height:400px;width:auto;max-width:100%;border-radius:9px;}
    @media(max-width:600px){.block-container{padding:1.5rem .9rem;}.ce-hero{padding:1rem;}.ce-result{padding:1rem;}}
    </style>""",unsafe_allow_html=True)

def page_intro(page):
    name,sub={"1":("Eleman hasar sınıfı","Fotoğraf analizi · mühendislik girdileri · eleman kaydı"),"2":("Doğruluk ve performans","Tekli ve toplu test · gerçek etiketlerle karşılaştırma"),"3":("Bina hasar sınıfı","Kategori 1 · dış ve iç inceleme · karar özeti")}[page]
    st.markdown(f'<div class="ce-hero"><div class="ce-kicker">MODEL 04 &nbsp; / &nbsp; {esc(page)} OF 3</div><h1>{esc(name)}</h1><p>{esc(sub)}</p></div>',unsafe_allow_html=True)
    st.caption("CE491 Bitirme Projesi • Araştırma prototipi; resmî hasar veya güvenli kullanım kararı değildir.")

def step_label(number,label):
    st.markdown(f'<div class="ce-step"><span>{esc(number)}</span>{esc(label)}</div>',unsafe_allow_html=True)

def result_card(label,value,grade=None,detail=""):
    accent=PALETTE.get(grade,"#285e92")
    st.markdown(f'<div class="ce-result" style="--accent:{accent}"><small>{esc(label)}</small><strong>{esc(value)}</strong><p>{esc(detail)}</p></div>',unsafe_allow_html=True)

def grade_chart(counts):
    grades=list("OABCD")
    frame=pd.DataFrame({"Sınıf":grades,"Eleman":[int(counts.get(g,0)) for g in grades]})
    st.vega_lite_chart(frame,{"mark":{"type":"bar","cornerRadiusTopLeft":5,"cornerRadiusTopRight":5},"encoding":{"x":{"field":"Sınıf","type":"ordinal","sort":grades,"axis":{"title":None,"labelAngle":0}},"y":{"field":"Eleman","type":"quantitative","axis":{"tickMinStep":1}},"color":{"field":"Sınıf","type":"nominal","scale":{"domain":grades,"range":[PALETTE[g] for g in grades]},"legend":None},"tooltip":[{"field":"Sınıf"},{"field":"Eleman"}]},"height":185},use_container_width=True)
    st.caption("Tüm binadaki benzersiz, doğrulanmış elemanların dağılımı; kritik kat sayımı ayrı yapılır.")

def accuracy_chart(correct,total):
    if total<=0:return
    frame=pd.DataFrame({"Sonuç":["Doğru","Yanlış / sonuç yok"],"Adet":[correct,total-correct]})
    st.vega_lite_chart(frame,{"mark":{"type":"bar","cornerRadiusEnd":4},"encoding":{"y":{"field":"Sonuç","type":"nominal","sort":["Doğru","Yanlış / sonuç yok"],"axis":{"title":None}},"x":{"field":"Adet","type":"quantitative","scale":{"domain":[0,total]},"axis":{"tickMinStep":1}},"color":{"field":"Sonuç","type":"nominal","scale":{"domain":["Doğru","Yanlış / sonuç yok"],"range":["#087f72","#b42336"]},"legend":None},"tooltip":[{"field":"Sonuç"},{"field":"Adet"}]},"height":105},use_container_width=True)

def decision_path(cat,external_result,internal,out):
    steps=[("Bina kapsamı",{"KATEGORI_1":"Kategori 1","KATEGORI_2":"Kategori 2","EKSIK":"Bilgi eksik","SINIR_INCELEME":"Sınır incelemesi","KAPSAM_DISI":"Kapsam dışı"}.get(cat,cat)),("Dış inceleme",external_result.get("reason","—"))]
    if internal:
        steps.append(("İç inceleme",f"En hasarlı kat: {internal.get('critical_floor') or 'Belirlenmedi'}"))
        if "vertical_C" in out: steps.append(("Düşey taşıyıcılar",f"C: {out['vertical_C']} · D: {out['vertical_D']}"))
    steps.append(("Karar",out.get("grade") or "Sınıf atanmadı"))
    for label,value in steps:st.markdown(f'<div class="ce-path"><b>{esc(label)}</b><span>{esc(value)}</span></div>',unsafe_allow_html=True)
