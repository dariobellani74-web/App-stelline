import geopandas as gpd, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from shapely.geometry import box, Point
from pyproj import Transformer
import sys

D = sys.argv[1]; OUT = sys.argv[2]
CRS = "EPSG:3035"
tr = Transformer.from_crs("EPSG:4326", CRS, always_xy=True)
P = lambda lon, lat: tr.transform(lon, lat)

w = gpd.read_file(f"{D}/ne_50m_admin_0_countries.geojson")
lakes = gpd.read_file(f"{D}/ne_50m_lakes.geojson")
clip = box(-40, 25, 75, 75)
w = w[w.intersects(clip)].copy()
w["geometry"] = w.geometry.intersection(clip)
w = w.to_crs(CRS)
lakes = lakes[lakes.intersects(clip)].to_crs(CRS)

pal = {0: "#f4b6c2", 1: "#c8dfb0", 2: "#f7d58b", 3: "#c9b3dc", 4: "#e3c08f", 5: "#a9cfa0", 6: "#f2a6a0"}
fixed = {"RUS": 0, "TUR": 2, "FRA": 3, "ITA": 1, "ESP": 2, "DEU": 0, "POL": 4, "UKR": 1, "NOR": 4,
         "SWE": 1, "FIN": 5, "GBR": 1, "IRL": 2, "ISL": 4, "PRT": 0, "ROU": 0, "BLR": 2}
eu = set("ALB AND AUT BEL BGR BIH BLR CHE CYP CZE DEU DNK ESP EST FIN FRA GBR GRC HRV HUN IRL ISL ITA "
         "KOS LIE LTU LUX LVA MCO MDA MKD MLT MNE NLD NOR POL PRT ROU RUS SMR SRB SVK SVN SWE TUR UKR VAT".split())
w["iso"] = w["ADM0_A3"]
colors = {}
idx = w.set_index("iso")
for iso in list(fixed) + [i for i in idx.index if i in eu and i not in fixed]:
    if iso not in idx.index: continue
    g = idx.loc[[iso]].geometry.iloc[0]
    if iso in fixed: colors[iso] = fixed[iso]; continue
    used = {colors[o] for o in colors if idx.loc[[o]].geometry.iloc[0].buffer(20000).intersects(g)}
    colors[iso] = next(c for c in [1, 2, 3, 4, 5, 6, 0] if c not in used)

xmin, ymin = P(-24, 34)[0], 1.30e6
fig, ax = plt.subplots(figsize=(16, 14), dpi=150)
ax.set_facecolor("#bfe0f0")
for _, r in w.iterrows():
    fc = pal[colors[r.iso]] if r.iso in colors else "#f3ecd2"
    gpd.GeoSeries([r.geometry]).plot(ax=ax, color=fc, edgecolor="#b07a5a" if r.iso in colors else "#d9c9a0",
                                     linewidth=0.6)
lakes.plot(ax=ax, color="#bfe0f0", edgecolor="#8fb8cc", linewidth=0.3)
X0, Y0 = P(-26, 40); X1, _ = P(52, 45)
ax.set_xlim(1.85e6, 7.15e6); ax.set_ylim(0.95e6, 5.55e6)
ax.set_axis_off()
from matplotlib.patches import Rectangle
ax.add_patch(Rectangle((1.85e6,0.95e6),5.3e6,4.6e6,fc="#bfe0f0",zorder=-1))

halo = [pe.withStroke(linewidth=2.5, foreground="white")]
def city(lon, lat, name, capital=True, dx=6, dy=4, ha="left", size=8.5):
    x, y = P(lon, lat)
    ax.plot(x, y, "o", ms=6 if capital else 4.5, mfc="#d62020" if capital else "#222", mec="#222", mew=0.8, zorder=5)
    ax.annotate(name.upper() if capital else name, (x, y), xytext=(dx if ha == "left" else -dx, dy),
                textcoords="offset points", ha=ha, va="center", fontsize=size,
                fontweight="bold" if capital else "normal", path_effects=halo, zorder=6)

def country(lon, lat, name, size=12, rot=0):
    x, y = P(lon, lat)
    ax.text(x, y, name, ha="center", va="center", fontsize=size, fontweight="bold", color="#3a3a3a",
            rotation=rot, path_effects=halo, zorder=4, family="DejaVu Sans", linespacing=0.95)

# --- Stati
for args in [(-18.0, 64.85, "ISLANDA", 12), (9.5, 61.6, "NORVEGIA", 14), (15.5, 63.5, "SVEZIA", 14),
             (26.5, 63.3, "FINLANDIA", 14), (42, 58, "R U S S I A", 20), (-8.0, 53.25, "IRLANDA", 10),
             (-1.2, 53.9, "REGNO\nUNITO", 10), (9.3, 56.0, "DANIMARCA", 10), (26.0, 58.65, "ESTONIA", 8.5),
             (26.6, 56.35, "LETTONIA", 8.5), (23.9, 55.4, "LITUANIA", 9), (28.0, 52.6, "BIELORUSSIA", 11),
             (19.0, 51.25, "POLONIA", 14), (10.3, 51.2, "GERMANIA", 14), (2.2, 46.1, "FRANCIA", 15),
             (-3.7, 39.7, "SPAGNA", 15), (-8.2, 39.9, "PORTO-\nGALLO", 9), (31.5, 49.2, "UCRAINA", 15),
             (15.6, 49.4, "REP. CECA", 8), (19.6, 48.75, "SLOVACCHIA", 8.5), (14.2, 47.55, "AUSTRIA", 10),
             (19.9, 46.6, "UNGHERIA", 10), (25.0, 45.9, "ROMANIA", 13), (28.4, 47.75, "MOLDAVIA", 6),
             (12.7, 42.5, "ITALIA", 13), (8.1, 46.45, "SVIZZERA", 7.5), (15.3, 45.25, "CROAZIA", 8),
             (21.0, 43.85, "SERBIA", 9), (25.6, 43.3, "BULGARIA", 11), (22.0, 39.6, "GRECIA", 12),
             (35.0, 38.0, "T U R C H I A", 16), (4.9, 50.15, "BELGIO", 7),
             (17.9, 44.3, "BOSNIA\nERZEGOVINA", 6.5)]:
    country(*args)

# Stati piccoli con etichetta a lato
small = [(14.5, 46.05, "SLOVENIA", 13.3, 44.85), (5.6, 52.3, "PAESI BASSI", 3.2, 53.5), (6.15, 49.65, "LUSSEMBURGO", 2.5, 49.35),
         (9.55, 47.15, "LIECHTENSTEIN", 7.9, 48.0), (7.42, 43.74, "MONACO", 8.2, 42.9),
         (1.55, 42.55, "ANDORRA", 1.6, 41.9), (12.45, 43.94, "S. MARINO", 10.8, 44.0),
         (12.45, 41.9, "CITTÀ DEL\nVATICANO", 9.9, 41.2), (19.3, 42.8, "MONTENEGRO", 18.1, 41.95),
         (21.0, 42.6, "KOSOVO", 20.9, 42.95), (20.0, 41.1, "ALBANIA", 18.4, 40.3),
         (21.7, 41.6, "MACEDONIA\nDEL NORD", 25.3, 39.9), (14.45, 35.9, "MALTA", 13.8, 35.4),
         (33.2, 35.1, "CIPRO", 33.2, 34.45)]
for lon, lat, name, tlon, tlat in small:
    x, y = P(lon, lat); tx, ty = P(tlon, tlat)
    ax.annotate(name, (x, y), xytext=(tx, ty), ha="center", va="center", fontsize=6.5, fontweight="bold",
                color="#3a3a3a", path_effects=halo, zorder=4,
                arrowprops=dict(arrowstyle="-", color="#777", lw=0.5) if (abs(tx - x) + abs(ty - y)) > 6e4 else None)

# --- Capitali
caps = [(-21.9, 64.15, "Reykjavik", 6, 0, "right"), (10.75, 59.91, "Oslo", 6, 4, "right"),
        (18.07, 59.33, "Stoccolma", 6, -6, "right"), (24.94, 60.17, "Helsinki", 6, 5, "right"),
        (24.75, 59.44, "Tallinn", 6, -1, "left"), (24.1, 56.95, "Riga", 6, 0, "right"),
        (25.28, 54.69, "Vilnius", 6, 0, "left"), (27.56, 53.9, "Minsk", 6, 0, "left"),
        (37.62, 55.75, "Mosca", 6, 0, "left"), (-6.26, 53.35, "Dublino", 6, -6, "left"),
        (-0.13, 51.5, "Londra", 6, -6, "right"), (12.57, 55.68, "Copenaghen", 6, -7, "right"),
        (4.9, 52.37, "Amsterdam", 6, 4, "left"), (4.35, 50.85, "Bruxelles", 6, 5, "right"),
        (6.13, 49.61, "", 6, 0, "left"), (13.4, 52.52, "Berlino", 6, 0, "left"),
        (21.01, 52.23, "Varsavia", 6, 0, "left"), (2.35, 48.86, "Parigi", 6, -6, "right"),
        (14.42, 50.08, "Praga", 6, 0, "left"), (17.11, 48.15, "Bratislava", 6, 3, "left"),
        (16.37, 48.21, "Vienna", 6, 5, "right"), (19.04, 47.5, "Budapest", 6, 0, "left"),
        (30.52, 50.45, "Kiev", 6, 0, "left"), (28.86, 47.01, "Chisinau", 6, -6, "left"),
        (7.45, 46.95, "Berna", 6, 6, "right"), (9.52, 47.14, "Vaduz", 6, -4, "left"),
        (14.51, 46.06, "Lubiana", 6, 4, "right"), (15.98, 45.81, "Zagabria", 6, 0, "left"),
        (26.1, 44.43, "Bucarest", 6, -5, "left"), (20.46, 44.82, "Belgrado", 6, 0, "left"),
        (18.41, 43.86, "Sarajevo", 6, -6, "right"), (19.26, 42.44, "Podgorica", 6, 6, "right"),
        (21.17, 42.66, "Pristina", 6, -1, "left"), (21.43, 42.0, "Skopje", 6, -6, "left"),
        (19.82, 41.33, "Tirana", 6, -3, "right"), (23.32, 42.7, "Sofia", 6, 0, "left"),
        (23.73, 37.98, "Atene", 6, -5, "left"), (32.86, 39.93, "Ankara", 6, 0, "left"),
        (33.36, 35.17, "Nicosia", 6, 5, "left"), (14.51, 35.9, "La Valletta", 6, -4, "left"),
        (12.5, 41.9, "Roma", 6, 3, "left"), (12.45, 43.94, "", 6, 0, "left"),
        (7.42, 43.74, "", 6, 0, "left"), (1.52, 42.51, "Andorra la Vella", 6, -5, "left"),
        (-3.7, 40.42, "Madrid", 6, 0, "right"), (-9.14, 38.72, "Lisbona", 6, 0, "right")]
for lon, lat, n, dx, dy, ha in caps:
    city(lon, lat, n, True, dx, dy, ha)

# --- Altre città
others = [(5.32, 60.39, "Bergen", "right"), (22.15, 65.58, "Luleå", "right"), (25.47, 65.01, "Oulu", "left"),
          (30.31, 59.94, "San Pietroburgo", "left"), (49.1, 55.8, "Kazan", "left"), (50.1, 53.2, "Samara", "left"),
          (44.5, 48.7, "Volgograd", "left"), (37.8, 48.0, "Doneck", "left"), (-4.25, 55.86, "Glasgow", "left"),
          (-5.93, 54.6, "Belfast", "left"), (-1.9, 52.49, "Birmingham", "left"), (9.99, 53.55, "Amburgo", "left"),
          (18.65, 54.35, "Danzica", "left"), (20.51, 54.71, "Kaliningrad", "left"), (-1.55, 47.22, "Nantes", "left"),
          (-8.4, 43.36, "La Coruña", "left"), (-2.93, 43.26, "Bilbao", "left"), (-8.61, 41.15, "Porto", "left"),
          (5.37, 43.3, "Marsiglia", "left"), (7.69, 45.07, "Torino", "left"), (9.19, 45.46, "Milano", "left"),
          (2.17, 41.39, "Barcellona", "left"), (14.27, 40.85, "Napoli", "left"), (28.98, 41.01, "Istanbul", "left"),
          (33.52, 44.6, "Sebastopoli", "left"), (-5.35, 36.14, "Gibilterra (R.U.)", "left"),
          (-5.32, 35.89, "Ceuta (Sp.)", "left"), (-2.94, 35.29, "Melilla (Sp.)", "left")]
dys={"Gibilterra (R.U.)":5,"Ceuta (Sp.)":-5}
for lon, lat, n, ha in others:
    city(lon, lat, n, False, 5, dys.get(n,0), ha, size=7.5)

# --- Isole, regioni, continenti (testi stampati, non mari)
for lon, lat, n, s in [(9.0, 40.0, "Sardegna", 7), (14.2, 37.5, "Sicilia", 7), (24.9, 35.0, "Creta", 7),
                       (28.0, 36.4, "Rodi", 7), (2.8, 39.0, "Isole Baleari", 7)]:
    x, y = P(lon, lat); ax.text(x, y, n, fontsize=s, style="italic", ha="center", path_effects=halo, zorder=4)
for lon, lat, n in [(14, 31.0, "A  F  R  I  C  A"), (44, 37.6, "A  S  I  A")]:
    x, y = P(lon, lat); ax.text(x, y, n, fontsize=13, ha="center", color="#555", fontweight="bold", zorder=4)

# --- Riquadro dati
ax.text(0.985, 0.985, "Superficie: 10 300 734 km²\nPopolazione: 743 milioni (2025)\nDensità: 72 ab./km²\nStati: 46",
        transform=ax.transAxes, ha="right", va="top", fontsize=13, linespacing=1.6,
        bbox=dict(boxstyle="round,pad=0.8", fc="white", ec="#ccc", alpha=0.95), zorder=10)
ax.set_title("EUROPA – carta politica", fontsize=20, fontweight="bold", pad=10)
plt.savefig(OUT, bbox_inches="tight", facecolor="white")
plt.savefig(OUT.replace(".png", ".pdf"), bbox_inches="tight", facecolor="white")
