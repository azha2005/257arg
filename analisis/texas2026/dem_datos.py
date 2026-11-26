from general_datos import write_rows
from votehub import read_layer, ThreadPoolExecutor, LAYERS

DEM = ("James_Talarico", "Jasmine_Crockett", "Ahmad_Hassan")
with ThreadPoolExecutor(max_workers=6) as pool:
    rows = read_layer(LAYERS[0], DEM, pool)
write_rows("votehub_dem_marzo.csv", ("geo_key","county","precinct",*DEM), rows)
print(len(rows), [sum(v) for v in zip(*(r[2:] for r in rows.values()))])
