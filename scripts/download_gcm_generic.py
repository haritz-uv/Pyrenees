from pathlib import Path
import sys, cdsapi

def download(experiment, periods, out, ensemble = "r2i1p1"):
    c = cdsapi.Client()
    for p in periods:
        target = out / f"hadgem2es_{experiment}_{p}_N46W-5S40E6_{ensemble}.zip"
        if target.exists():
            continue
        c.retrieve("projections-cmip5-daily-single-levels", {
        "experiment": experiment,
        "variable": ["maximum_2m_temperature_in_the_last_24_hours",
                     "minimum_2m_temperature_in_the_last_24_hours",
                     "mean_precipitation_flux"],
        "model": "hadgem2_es", "ensemble_member": ensemble,
        "period": p, "area": [46, -5, 40, 6], "format": "zip",
        }).download(str(target))


out = Path("data/raw/gcm"); out.mkdir(parents=True, exist_ok=True)

period_historical = ["19500101-19591230",
        "19600101-19691230",
        "19700101-19791230",
        "19800101-19891230",
        "19900101-19991230",
        "20000101-20051230"
]

period_rcp = ["20051201-20151130",
    "20151201-20251130",
    "20251201-20351130",
    "20351201-20451130",
    "20451201-20551130",
    "20551201-20651130",
    "20651201-20751130",
    "20751201-20851130",
    "20851201-20951130",
    "20951201-21001130",
    "21001201-21001230"]

download("historical", period_historical, out)
download("rcp_8_5", period_rcp, out)
download('rcp_4_5', period_rcp, out)

