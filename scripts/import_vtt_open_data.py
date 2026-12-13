"""Import open VTT routes to a staging directory; never publish automatically."""
import json, re, math, hashlib, unicodedata, urllib.request, pathlib, xml.etree.ElementTree as ET
from collections import Counter
OUT=pathlib.Path("staging/vtt-open-data")
SOURCES={
"paca":("https://www.data.gouv.fr/api/1/datasets/parcs-naturels-regionaux-itineraires-de-randonnees-a-pied-a-velo-a-vtt-et-a-cheval-publie-dans-chemins-des-parcs/","Parcs naturels régionaux de Provence-Alpes-Côte d'Azur"),
"morvan":("https://ckan2.data.arnia-bfc.fr/dataset/b135a0d6-d34c-4e24-98dc-02d70ff600c6/resource/1525b79e-f852-44e2-bb51-05b69117757c/download/grandes-itinera_3817444d_4ae2308_92732be3_grandes_itinerances_dans_parc_naturel_regional_du_.geojson","Parc naturel régional du Morvan")}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"MTB-Explorer open-data importer"}),timeout=120) as r:
        return json.load(r)
def norm(s):
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()
def parts(g):
    if g.get("type")=="LineString": return [g["coordinates"]]
    if g.get("type")=="MultiLineString": return g["coordinates"]
    return []
def valid(seg):
    return len(seg)>=2 and all(len(p)>=2 and all(isinstance(v,(int,float)) and math.isfinite(v) for v in p[:2]) and -6<=p[0]<=10 and 41<=p[1]<=52 for p in seg)
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    report={}
    for key,(url,producer) in SOURCES.items():
        doc=get(url)
        if key=="paca":
            resource=next(r for r in doc["resources"] if r["id"]=="65e9da4c-789f-4464-a0c0-3c66a1b0e8e0")
            url=resource["url"]; doc=get(url)
        assert doc["type"]=="FeatureCollection"
        seen=set(); selected=[]; rejected=0; practices=Counter(); geom_types=Counter()
        folder=OUT/key; folder.mkdir(exist_ok=True)
        for f in doc["features"]:
            p=f.get("properties") or {}
            # Conservative: explicit activity field only, or named Morvan traversal.
            practices[str(p.get("practice"))]+=1
            geom_types[str((f.get("geometry") or {}).get("type"))]+=1
            activity=" ".join(norm(v) for k,v in p.items() if re.search(r"activ|prati|practice|disciplin|sport|type|usage",norm(k)))
            name=next((str(v) for k,v in p.items() if norm(k) in ("nom","name","titre","libelle") and v), "")
            is_vtt=bool(re.search(r"\bvtt\b|\bvttae\b|\bvt tae\b|\bmountain bik",activity))
            if key=="morvan": is_vtt=bool(re.search(r"grande traversee du morvan|\bgtm\b",norm(name))) or is_vtt
            if not is_vtt: continue
            segs=parts(f.get("geometry") or {})
            if not segs or not all(valid(s) for s in segs): rejected+=1; continue
            signature=hashlib.sha256(json.dumps(segs,separators=(",",":")).encode()).hexdigest()
            if signature in seen: continue
            seen.add(signature)
            root=ET.Element("gpx",{"version":"1.1","creator":"MTB Explorer","xmlns":"http://www.topografix.com/GPX/1/1"})
            meta=ET.SubElement(root,"metadata"); ET.SubElement(meta,"desc").text=producer+" | Licence Ouverte 2.0 | "+url
            trk=ET.SubElement(root,"trk"); ET.SubElement(trk,"name").text=name or signature[:12]
            for s in segs:
                ts=ET.SubElement(trk,"trkseg")
                for pt in s: ET.SubElement(ts,"trkpt",lat=str(pt[1]),lon=str(pt[0]))
            filename=signature[:20]+".gpx"; ET.ElementTree(root).write(folder/filename,encoding="utf-8",xml_declaration=True)
            selected.append({"name":name,"file":filename,"source":url,"producer":producer,"license":"Etalab-2.0","status":"review_required","properties":p})
        report[key]={"source":url,"total":len(doc["features"]),"selected":len(selected),"invalid":rejected,"practices":dict(practices),"geometry_types":dict(geom_types),"routes":selected,"property_keys":sorted({k for f in doc["features"] for k in (f.get("properties") or {})})}
    (OUT/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:{x:y for x,y in v.items() if x!="routes"} for k,v in report.items()},ensure_ascii=False))
if __name__=="__main__": main()
