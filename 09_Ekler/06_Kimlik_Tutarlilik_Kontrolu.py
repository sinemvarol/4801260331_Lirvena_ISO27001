#!/usr/bin/env python3
"""
Lirvena BGYS deposu - kimlik ve izlenebilirlik tutarlılık kontrolü (TOOL-001)

Kullanım (depo kök klasöründen):
    python3 09_Ekler/06_Kimlik_Tutarlilik_Kontrolu.py

Ne kontrol eder:
  - Tüm CSV dosyalarının ayrıştırılabilmesi ve satırların başlıkla aynı sütun sayısına sahip olması
  - Varlık -> Risk -> İşleme planı -> SoA -> Kanıt zincirindeki kimliklerin birbirini bulması
  - Risk puanlarının Olasılık x Etki ile, seviyelerin metodoloji eşikleriyle tutarlı olması
  - Artık risk kabulünün metodolojideki yetkili rolle yapılması
  - SoA'nın Ek A'daki 93 kontrolün tamamını bir kez içermesi ve her kararın gerekçeli olması
  - Belgelerde geçen doküman kimliklerinin doküman envanterinde, envanterdeki dosyaların diskte bulunması
  - Doldurulmamış şablon yer tutucuları
  - Ödevdeki asgari sayılar

Çıktı: HATA (teslimden önce düzeltilmeli) ve UYARI (gözden geçirilmeli) listeleri.
Yalnız Python standart kütüphanesini kullanır.
"""
import csv
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
HATALAR, UYARILAR = [], []


def hata(m):
    HATALAR.append(m)


def uyari(m):
    UYARILAR.append(m)


def oku(yol):
    p = KOK / yol
    if not p.exists():
        hata(f"Dosya yok: {yol}")
        return []
    with open(p, encoding="utf-8-sig", newline="") as f:
        satirlar = list(csv.reader(f, delimiter=";"))
    if not satirlar:
        hata(f"Boş CSV: {yol}")
        return []
    baslik = satirlar[0]
    for i, s in enumerate(satirlar[1:], start=2):
        if s and len(s) != len(baslik):
            hata(f"{yol} satır {i}: {len(s)} sütun var, başlıkta {len(baslik)} var")
    return [dict(zip(baslik, s)) for s in satirlar[1:] if s]


def kimlikler(metin, onek):
    return set(re.findall(rf"\b{onek}-\d{{2,3}}\b", metin or ""))


def seviye(puan):
    if puan <= 4:
        return "Düşük"
    if puan <= 9:
        return "Orta"
    if puan <= 16:
        return "Yüksek"
    return "Kritik"


# Ek A 2022 kontrol kimlikleri: 37 + 8 + 14 + 34 = 93
EKA = [f"A.5.{i}" for i in range(1, 38)] + [f"A.6.{i}" for i in range(1, 9)] + \
      [f"A.7.{i}" for i in range(1, 15)] + [f"A.8.{i}" for i in range(1, 35)]

# --- Kayıtları oku ---
taraf = oku("01_Kurulus_Baglami/03_Ilgili_Taraflar_ve_Gereksinimler.csv")
varlik = oku("03_Planlama/02_Varlik_Envanteri.csv")
risk = oku("03_Planlama/03_Risk_Kaydi.csv")
rip = oku("03_Planlama/04_Risk_Isleme_Plani.csv")
soa = oku("03_Planlama/05_Uygulanabilirlik_Bildirgesi.csv")
hedef = oku("03_Planlama/06_BGYS_Hedefleri.csv")
envanter = oku("00_Dokuman_Envanteri.csv")
kanit_p = KOK / "08_EkA_Kontrol_Kanitlari/01_Kanit_Indeksi.csv"
kanit = oku("08_EkA_Kontrol_Kanitlari/01_Kanit_Indeksi.csv") if kanit_p.exists() else []
kpi_p = KOK / "06_Performans_Degerlendirme/01_Izleme_Olcme_Plani.csv"
kpi = oku("06_Performans_Degerlendirme/01_Izleme_Olcme_Plani.csv") if kpi_p.exists() else []

# Diğer CSV'lerin sütun sayısı kontrolü
for p in sorted(KOK.rglob("*.csv")):
    oku(p.relative_to(KOK).as_posix())

# --- Asgari sayılar ---
taraflar = {t["Taraf_ID"] for t in taraf}
gereksinimler = {t.get("Gereksinim_ID") for t in taraf if t.get("BGYSde_Ele_Alinacak_mi", "").startswith("Evet")}
if len(taraflar) < 5:
    hata(f"İlgili taraf sayısı {len(taraflar)} (asgari 5)")
if len(gereksinimler) < 10:
    hata(f"BGYS'de ele alınan gereksinim sayısı {len(gereksinimler)} (asgari 10)")
if len(varlik) < 15:
    hata(f"Varlık sayısı {len(varlik)} (asgari 15)")
if len(risk) < 15:
    hata(f"Risk sayısı {len(risk)} (asgari 15)")
if len(hedef) < 3:
    hata(f"Hedef sayısı {len(hedef)} (asgari 3)")
if not any(t.get("Iklimle_Ilgili_mi") == "Evet" for t in taraf):
    uyari("İlgili taraf kaydında iklimle ilgili gereksinim yok (Amd 1:2024)")

# --- Varlık ---
var_ids = [v["Varlik_ID"] for v in varlik]
if len(var_ids) != len(set(var_ids)):
    hata("Varlık envanterinde tekrar eden kimlik var")
var_ids = set(var_ids)

# --- Risk kaydı ---
rip_by_id = {r["Plan_ID"]: r for r in rip}
risk_ids = set()
for r in risk:
    rid = r["Risk_ID"]
    risk_ids.add(rid)
    for v in kimlikler(r["Varlik_veya_Surec"], "VAR"):
        if v not in var_ids:
            hata(f"{rid}: {v} varlık envanterinde yok")
    try:
        o, e, p = int(r["Dogal_Olasilik"]), int(r["Dogal_Etki"]), int(r["Dogal_Puan"])
        ao, ae, ap = int(r["Artik_Olasilik"]), int(r["Artik_Etki"]), int(r["Artik_Puan"])
    except ValueError:
        hata(f"{rid}: olasılık, etki veya puan sayı değil")
        continue
    if not all(1 <= x <= 5 for x in (o, e, ao, ae)):
        hata(f"{rid}: 1-5 ölçeği dışında değer")
    if o * e != p:
        hata(f"{rid}: doğal puan {p}, oysa {o}x{e}={o * e}")
    if ao * ae != ap:
        hata(f"{rid}: artık puan {ap}, oysa {ao}x{ae}={ao * ae}")
    if r.get("Dogal_Seviye") and r["Dogal_Seviye"] != seviye(p):
        hata(f"{rid}: doğal seviye '{r['Dogal_Seviye']}', metodolojiye göre '{seviye(p)}'")
    if r.get("Artik_Seviye") and r["Artik_Seviye"] != seviye(ap):
        hata(f"{rid}: artık seviye '{r['Artik_Seviye']}', metodolojiye göre '{seviye(ap)}'")
    if ap > p:
        hata(f"{rid}: artık risk doğal riskten büyük")
    kabul = r["Kabul_Karari"]
    sv = seviye(ap)
    if sv == "Kritik":
        hata(f"{rid}: artık risk Kritik, metodolojiye göre kabul edilemez")
    elif sv == "Yüksek" and "Genel Müdür" not in kabul:
        hata(f"{rid}: Yüksek artık risk yalnız Genel Müdür tarafından kabul edilebilir")
    elif sv == "Yüksek" and "geçerlilik" not in kabul:
        uyari(f"{rid}: Yüksek artık risk kabulünde süre (geçerlilik) belirtilmemiş")
    elif sv == "Orta" and "BGYS Yöneticisi" not in kabul and "Genel Müdür" not in kabul:
        hata(f"{rid}: Orta artık risk BGYS Yöneticisi veya üstü tarafından kabul edilmeli")
    elif sv == "Düşük" and not kabul.strip():
        hata(f"{rid}: Düşük artık risk için kabul kaydı boş")
    pid = r["Plan_ID"]
    if pid not in rip_by_id:
        hata(f"{rid}: {pid} risk işleme planında yok")
    elif rip_by_id[pid]["Risk_ID"] != rid:
        hata(f"{pid}: risk işleme planında {rip_by_id[pid]['Risk_ID']} yazıyor, risk kaydında {rid}")

# --- SoA ---
soa_by_id = {}
for s in soa:
    k = s["Kontrol_ID"]
    if k in soa_by_id:
        hata(f"SoA'da {k} birden fazla kez var")
    soa_by_id[k] = s
    if s["Uygulanabilir_mi"] not in ("Evet", "Hayır"):
        hata(f"SoA {k}: uygulanabilirlik kararı Evet/Hayır değil")
    if len(s["Gerekce"].strip()) < 25:
        hata(f"SoA {k}: gerekçe çok kısa veya boş")
    if s["Uygulanabilir_mi"] == "Hayır" and len(s["Gerekce"]) < 60:
        hata(f"SoA {k}: hariç tutma gerekçesi yetersiz")
    if not s["Kontrol_Sahibi"].strip() or not s["Kanit_Referansi"].strip():
        hata(f"SoA {k}: sahip veya kanıt referansı boş")
    for rk in kimlikler(s["Secim_Dayanagi"], "RSK"):
        if rk not in risk_ids:
            hata(f"SoA {k}: seçim dayanağındaki {rk} risk kaydında yok")
eksik = [k for k in EKA if k not in soa_by_id]
fazla = [k for k in soa_by_id if k not in EKA]
if eksik:
    hata(f"SoA'da eksik kontroller: {', '.join(eksik)}")
if fazla:
    hata(f"SoA'da Ek A'da olmayan kimlikler: {', '.join(fazla)}")

# --- Risk işleme planı ---
for r in rip:
    pid = r["Plan_ID"]
    if r["Risk_ID"] not in risk_ids:
        hata(f"{pid}: {r['Risk_ID']} risk kaydında yok")
    kontroller = re.findall(r"A\.\d+\.\d+", r["EkA_Kontrol_ID"])
    if not kontroller and "kabul" not in r["EkA_Kontrol_ID"].lower():
        hata(f"{pid}: Ek A kontrolü yok ve kabul kararı da belirtilmemiş")
    for k in kontroller:
        if k not in soa_by_id:
            hata(f"{pid}: {k} SoA'da yok")
        elif soa_by_id[k]["Uygulanabilir_mi"] != "Evet":
            hata(f"{pid}: {k} SoA'da hariç tutulmuş ama işleme planında seçilmiş")
    if not kimlikler(r["Kanit_ID"], "KAN"):
        hata(f"{pid}: kanıt kimliği yok")

# --- Kanıt kimlikleri ---
kan_ref = set()
for r in rip:
    kan_ref |= kimlikler(r["Kanit_ID"], "KAN")
for s in soa:
    kan_ref |= kimlikler(s["Kanit_Referansi"], "KAN")
for r in risk:
    kan_ref |= kimlikler(r["Kabul_Karari"], "KAN")
kan_idx = {k["Kanit_ID"] for k in kanit if re.match(r"KAN-\d+", k.get("Kanit_ID", "")) and "[" not in k.get("Kanit_Adi", "[")}
eksik_kan = sorted(kan_ref - kan_idx)
if eksik_kan:
    uyari(f"Kanıt indeksinde henüz bulunmayan {len(eksik_kan)} kanıt kimliği: {', '.join(eksik_kan)}")
for k in kanit:
    if k.get("Kontrol_ID", "").startswith("A.") and k["Kontrol_ID"] not in soa_by_id and "[" not in k["Kontrol_ID"]:
        for kk in re.findall(r"A\.\d+\.\d+", k["Kontrol_ID"]):
            if kk not in soa_by_id:
                hata(f"{k['Kanit_ID']}: {kk} SoA'da yok")

# --- Kanıt dosya yolları ve ayrıntılı kontrol dağılımı ---
for k in kanit:
    ref = k.get("Dosya_Yolu_veya_Referans", "")
    if not ref or "[" in ref:
        continue
    yol, _, capa = ref.partition("#")
    if not (KOK / yol).exists():
        hata(f"{k['Kanit_ID']}: kanıt dosyası yok -> {yol}")
    elif capa:
        metin = (KOK / yol).read_text(encoding="utf-8-sig")
        basliklar = {re.sub(r"[^a-z0-9-]", "", h.strip().lower().replace(" ", "-")) for h in re.findall(r"^#+\s+(.+)$", metin, re.M)}
        if capa not in basliklar:
            hata(f"{k['Kanit_ID']}: {yol} içinde '#{capa}' başlığı yok")
grup_sayisi = {"A5": 0, "A6": 0, "A7": 0, "A8": 0}
for p in (KOK / "08_EkA_Kontrol_Kanitlari").rglob("A.*_Test_Formu.md"):
    kid = p.name.split("_")[0]
    grup_sayisi["A" + kid.split(".")[1]] += 1
    if kid not in soa_by_id or soa_by_id[kid]["Uygulanabilir_mi"] != "Evet":
        hata(f"{p.name}: {kid} SoA'da uygulanabilir değil")
    if not (p.parent / f"{kid}_Uygulama_Aciklamasi.md").exists():
        hata(f"{kid}: uygulama açıklaması dosyası yok")
    metin = p.read_text(encoding="utf-8")
    if re.search(r"Sonuç:\*\*\s*(Kısmen etkili|Etkisiz)", metin) and not re.search(r"DUF-\d{3}", metin):
        hata(f"{p.name}: kısmen etkili veya etkisiz test düzeltici faaliyete bağlanmamış")
toplam_detay = sum(grup_sayisi.values())
if toplam_detay < 12:
    hata(f"Ayrıntılı kontrol sayısı {toplam_detay} (asgari 12)")
if grup_sayisi["A5"] < 4 or grup_sayisi["A6"] < 2 or grup_sayisi["A7"] < 2 or grup_sayisi["A8"] < 4:
    uyari(f"Ayrıntılı kontrol dağılımı önerilenden farklı (4/2/2/4): {grup_sayisi}")

# --- Düzeltici faaliyet kimlikleri ---
duf_p = KOK / "07_Iyilestirme/01_Uygunsuzluk_ve_Duzeltici_Faaliyet.csv"
duf_idx = {d["DUF_ID"] for d in (oku("07_Iyilestirme/01_Uygunsuzluk_ve_Duzeltici_Faaliyet.csv") if duf_p.exists() else []) if "[" not in d.get("Uygunsuzluk", "[")}
duf_ref = set()
for p in KOK.rglob("*.md"):
    duf_ref |= kimlikler(p.read_text(encoding="utf-8-sig"), "DUF")
if duf_ref - duf_idx:
    uyari(f"Düzeltici faaliyet kaydında henüz bulunmayan DUF kimlikleri: {', '.join(sorted(duf_ref - duf_idx))}")

# --- KPI kimlikleri ---
kpi_idx = {k["KPI_ID"] for k in kpi if "[" not in k.get("Olculen_Konu", "[")}
kpi_ref = set()
for h in hedef:
    kpi_ref |= kimlikler(h["Olcum_Gostergesi"] + " " + h["Hedef"], "KPI")
for r in rip:
    kpi_ref |= kimlikler(r["Basari_Olcutu"], "KPI")
if kpi_ref - kpi_idx:
    uyari(f"İzleme-ölçme planında henüz tanımlı olmayan KPI'lar: {', '.join(sorted(kpi_ref - kpi_idx))}")

# --- Doküman envanteri ---
env_ids = {}
for d in envanter:
    env_ids[d["Dokuman_ID"]] = d
    yol = d["Dosya"]
    if not (KOK / yol).exists():
        if d["Durum"].startswith("Hazırlanacak"):
            uyari(f"Envanterde planlanan ama henüz olmayan dosya: {d['Dokuman_ID']} -> {yol}")
        else:
            hata(f"Envanterdeki dosya diskte yok: {d['Dokuman_ID']} -> {yol}")
listelenen = {d["Dosya"] for d in envanter}
for p in sorted(KOK.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".csv", ".py", ".pptx", ".pdf"):
        rel = p.relative_to(KOK).as_posix()
        if rel not in listelenen and not rel.startswith("00_") and "README" not in rel and not rel.endswith("00_OKU_BENI.md"):
            uyari(f"Doküman envanterinde listelenmeyen dosya: {rel}")

DOC_DESEN = r"\b(?:POL|PRC|DOC|REG|MET|OPS|PLN|WFL|AUD|MGT)-\d{3}\b"
for p in sorted(KOK.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".csv") and "10_Politika_Prosedur_Is_Akislari/0" not in p.as_posix():
        metin = p.read_text(encoding="utf-8-sig")
        for d in sorted(set(re.findall(DOC_DESEN, metin))):
            if d not in env_ids:
                hata(f"{p.relative_to(KOK).as_posix()}: {d} doküman envanterinde yok")

# --- Yer tutucular ---
SABLONLAR = {d["Dosya"] for d in envanter if d["Durum"].startswith("Şablon")}
YER_TUTUCU = re.compile(r"\[(?: |GG\.AA\.YYYY|Rol[^\]]*|KAN-xxx|A\.x\.y[^\]]*|RSK-xxx|1-5|O x E|Evet/Hay[ıi]r|Taslak|Onay/Red|Uygun/Düzeltme gerekli)\]|\[KURULUŞ\]")
for p in sorted(KOK.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".csv") and p.relative_to(KOK).as_posix() not in SABLONLAR:
        metin = p.read_text(encoding="utf-8-sig")
        n = len(YER_TUTUCU.findall(metin))
        if n:
            uyari(f"Doldurulmamış yer tutucu ({n} adet): {p.relative_to(KOK).as_posix()}")

# --- Gizlilik taraması (basit) ---
GIZLI = [(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "IP adresi"), (r"\b[1-9]\d{10}\b", "11 haneli sayı (T.C. kimlik no olabilir)"),
         (r"(?i)(?:password|parola|şifre)\s*[:=]\s*\S+", "parola ifadesi"), (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "özel anahtar")]
for p in sorted(KOK.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".csv", ".txt", ".log", ".json"):
        metin = p.read_text(encoding="utf-8-sig", errors="ignore")
        for desen, ad in GIZLI:
            if re.search(desen, metin):
                uyari(f"Olası hassas bilgi ({ad}): {p.relative_to(KOK).as_posix()}")

# --- Rapor ---
print(f"Varlık: {len(varlik)} | Risk: {len(risk)} | İşleme planı: {len(rip)} | SoA: {len(soa)} kontrol "
      f"({sum(s['Uygulanabilir_mi'] == 'Evet' for s in soa)} uygulanabilir) | İlgili taraf: {len(taraflar)} | "
      f"Gereksinim: {len(gereksinimler)} | Hedef: {len(hedef)} | Kanıt indeksi: {len(kan_idx)} | "
      f"Ayrıntılı kontrol: {toplam_detay} {grup_sayisi}")
print()
print(f"HATA ({len(HATALAR)})")
for m in HATALAR:
    print("  -", m)
print(f"UYARI ({len(UYARILAR)})")
for m in UYARILAR:
    print("  -", m)
sys.exit(1 if HATALAR else 0)
