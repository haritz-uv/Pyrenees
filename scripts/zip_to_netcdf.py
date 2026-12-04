from pathlib import Path
import zipfile
import xarray as xr

#We want to save EOBS and GCM data in .nc files. 1 for eobs and 3 for GCM (one for each experiment: historical, rcp4.5 and rcp8.5)

def unzip_once(source, destiny):
    """Unzips all .zip files from source into destiny, but only if destiny is empty"""
    destiny.mkdir(parents=True, exist_ok=True)
    if any(destiny.glob("*.nc")):
        print(f"{destiny} is not empty, skipping unzip")
        return
    for z in sorted(source.glob("*.zip")):
        with zipfile.ZipFile(z) as zf:
            zf.extractall(destiny)

def save_to_netcdf(ds, out):
    """Saves a xarray.Dataset to a .nc file, with standard compression settings. Creates the parent folder if it does not exist"""
    out.parent.mkdir(parents=True, exist_ok=True)
    ds.to_netcdf(out, encoding={v: {"zlib": True, "complevel": 4} for v in ds.data_vars})


ROOT = Path(r"C:\Users\hment\Documents\pyrenees-downscaling")
RAW = ROOT / "data" / "raw"
INTERIM = ROOT / "data" / "interim"

#We will crop the data into our ROI
N, W, S, E = 46, -5, 40, 6 #ROI for the Pyrenees, in degrees
print("EOBS...\n")
# -----------EOBS--------------
unzip_once(RAW / "eobs", RAW / "eobs_nc" )

#The names of the variables are different between the EOBS and the GCM data, so we need to rename them.
#The standard will be the GCM names

variables = {"rr": "pr", "tx": "tasmax", "tn": "tasmin"}
out_eobs = INTERIM / "eobs" / "eobs_N46W-5S40E6.nc"
if out_eobs.exists():
    print(f"{out_eobs} already exists, skipping EOBS processing")
else:
    data_eobs = {}
    for v_eobs, v_std in variables.items():
        files = sorted((RAW / "eobs_nc").glob(f"{v_eobs}_*.nc"))
        with xr.open_mfdataset(files, combine="by_coords", chunks={"time":365}) as ds:
            crop = ds[v_eobs].sel(latitude=slice(S, N), longitude=slice(W, E))#crop
            crop = crop.assign_coords(latitude = crop.latitude.round(3), longitude = crop.longitude.round(3)) #round coordinates as each variable comes from a different file and coordinates can slightly differ.
            data_eobs[v_std] = crop.load() #Here we rename

    eobs_ds = xr.Dataset(data_eobs).rename({"latitude": "lat", "longitude": "lon"})
    save_to_netcdf(eobs_ds, out_eobs)
    print("status: EOBS ok\n")

#Elevation data (implemented afterwards, so its out of the main loop)
elev_zip = RAW / "eobs" / "eobs_elev_0.1deg_v34.0e.zip"
elev_path = RAW / 'eobs_nc'

if not any(elev_path.glob('elev_*.nc')):
    with zipfile.ZipFile(elev_zip) as zf:
        zf.extractall(elev_path)

elev_file = sorted(elev_path.glob('elev_*.nc'))[0]
with xr.open_dataset(elev_file) as ds:
    ds = ds.sortby(['latitude', 'longitude']) #sort coordinates to match the other datasets
    elev = ds['elevation'].sel(latitude=slice(S, N), longitude=slice(W, E))
    elev = elev.assign_coords(latitude = elev.latitude.round(3), longitude = elev.longitude.round(3))
    elev = elev.rename({'latitude':'lat', 'longitude':'lon'}).load()

save_to_netcdf(elev.to_dataset(name='elevation'), INTERIM / "eobs" / "eobs_elev_N46W-5S40E6.nc")

#-------------GCM-----------------
#For the GCM data, same procedure but we iterate on experiments
print("status: GCM...\n")
unzip_once(RAW / "gcm", RAW / "gcm_nc")



# Save the data in a single .nc file for the three experiments: historical, rcp4.5 and rcp8.5
for exp in ["historical", "rcp45", "rcp85"]:

    out_gcm = INTERIM / "gcm" / f"gcm_{exp}.nc"
    if out_gcm.exists():
        print(f"{out_gcm} already exists, skipping {exp} processing")
    else:
        data_gcm = {}
        for v in ["pr", "tasmax", "tasmin"]:
            files = sorted((RAW / "gcm_nc").glob(f"{v}_*_{exp}_*.nc"))
            variable = xr.open_mfdataset(files, combine="by_coords",
                                    data_vars="minimal", coords="minimal", compat="override").load()
            data_gcm[v] = variable[v]

        save_to_netcdf(xr.Dataset(data_gcm), INTERIM / "gcm" / f"gcm_{exp}.nc")
        print("status: ", exp, " ok\n")
