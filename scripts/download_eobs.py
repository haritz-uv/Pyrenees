import cdsapi
from pathlib import Path
ROOT = Path(r"C:\Users\hment\Documents\pyrenees-downscaling")
out = ROOT / "data" / "raw" / "eobs"
out.mkdir(parents=True, exist_ok=True)

client = cdsapi.Client()
dataset = "insitu-gridded-observations-europe"
common = {"licence_type": "open_data_licence",
          "grid_resolution": "0_1deg",
          "version": ["34_0e"]          
          }
for var, short in [("minimum_temperature", "tn"),
                   ("maximum_temperature", "tx"),
                   ("precipitation_amount", "rr")]:
    target = out / f"eobs_{short}_ensmean_0.1deg_v34.0e.zip"
    if target.exists():          # no repite lo ya descargado
        continue
    client.retrieve(dataset, {**common, 'product_type':'ensemble_mean', 'variable': [var]}).download(str(target))

target=out/'eobs_elev_0.1deg_v34.0e.zip'
if not target.exists():
    client.retrieve(dataset, {**common, 'product_type':'elevation', 'variable':['land_surface_elevation']}).download(str(target))