"""ARA 1012 Ocean Atlas core: basins, currents and places (offline)."""
import json
BACIAS=[{"nome": "Pacific", "area": 165.2, "profundidadeMedia": 4280, "profundidadeMaxima": 10935, "correntes": ["Kuroshio", "Humboldt"], "lugares": ["Mariana Trench", "Galápagos"]}, {"nome": "Atlantic", "area": 106.5, "profundidadeMedia": 3646, "profundidadeMaxima": 8376, "correntes": ["Gulf Stream", "Brazil Current"], "lugares": ["Mid-Atlantic Ridge", "Azores"]}, {"nome": "Indian", "area": 70.6, "profundidadeMedia": 3741, "profundidadeMaxima": 7258, "correntes": ["Agulhas", "Somali Current"], "lugares": ["Java Trench", "Maldives"]}, {"nome": "Southern", "area": 20.3, "profundidadeMedia": 3270, "profundidadeMaxima": 7236, "correntes": ["Antarctic Circumpolar"], "lugares": ["South Sandwich Trench"]}, {"nome": "Arctic", "area": 14.1, "profundidadeMedia": 1205, "profundidadeMaxima": 5550, "correntes": ["Transpolar Drift"], "lugares": ["Lomonosov Ridge"]}]
def buscar(query=""):
    q=(query or "").strip().lower()
    if not q: return list(BACIAS)
    return [b for b in BACIAS if q in json.dumps(b,ensure_ascii=False).lower()]
def resumo(bacias=None):
    bs=bacias if bacias is not None else BACIAS
    return {"total":len(bs),"areaTotal":round(sum(b["area"] for b in bs),1),
      "maisProfunda":max(bs,key=lambda b:b["profundidadeMaxima"])["nome"] if bs else None,
      "correntes":sum(len(b["correntes"]) for b in bs)}
def demo():
    return {"agente":"ara1012","referencia":"2026-12-17","bacias":BACIAS,"resumo":resumo()}
def atlas(payload):
    bs=buscar(str(payload.get("query","")))
    return {"agente":"ara1012","query":payload.get("query",""),"bacias":bs,"resumo":resumo(bs)}
def grafico_svg():
    mx=max(b["area"] for b in BACIAS); bars=[]
    for i,b in enumerate(BACIAS):
        h=round(240*b["area"]/mx); x=60+i*110
        bars.append(f'<rect x="{x}" y="{300-h}" width="70" height="{h}" rx="8" fill="#22d3ee"/>'
          f'<text x="{x+35}" y="325" text-anchor="middle" fill="#eef2ff" font-family="sans-serif" font-size="14">{b["nome"]}</text>'
          f'<text x="{x+35}" y="{290-h}" text-anchor="middle" fill="#a5f3fc" font-family="sans-serif" font-size="14">{b["area"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 350">'
      '<rect width="640" height="350" fill="#050914"/>'
      '<text x="60" y="40" fill="#eef2ff" font-family="sans-serif" font-size="22" font-weight="bold">Ocean basin area (M km2)</text>'
      + "".join(bars) + "</svg>\n")
