import numpy as np
import xarray as xr


def unit_change(ds):
    ds = ds.copy()
    for v in ["tasmax", "tasmin"]:
        attrs = ds[v].attrs
        if attrs.get("units") == "K":
            ds[v] = ds[v] - 273.15
        ds[v].attrs = {**attrs, "units": "degC"}

    attrs = ds["pr"].attrs
    if attrs.get("units") == "kg m-2 s-1":
        ds["pr"] = ds["pr"] * 86400
    ds["pr"].attrs = {**attrs, "units": "mm/d"}
    return ds


def time_check(ds, name, start, end, calendar = '360_day'):
    t = ds.indexes['time']
    assert t.is_unique, f"Time coordinate is not unique in {name}"
    assert t.is_monotonic_increasing, f"Time coordinate is not monotonic increasing in {name}"
    expected_time = xr.date_range(start=start, end=end, freq='D', calendar=calendar, use_cftime=True)
    t_strftime = set(t.strftime("%Y-%m-%d"))
    missing = [d for d in expected_time.strftime("%Y-%m-%d") if d not in t_strftime]
    assert len(missing) == 0, f"Missing {len(missing)} days in {name}"
    print(f"status: {name} ok. {t[0]} to {t[-1]}, [{len(t)} days]")

def check_same_grid(a,b):
    '''assert equal grid coordinates for two xarray datasets'''
       
    assert np.array_equal(a.lat.values, b.lat.values), F"Latitude coordinates do not match, lat: {a.lat.values.size} , lon: {b.lat.values.size} "
    assert np.array_equal(a.lon.values, b.lon.values), F"Longitude coordinates do not match, lon: {a.lon.values.size} , lon: {b.lon.values.size} "
    print(f'Both datasets have the same number of grid cells')

def check_units(ds, expected = {'tasmax':'degC', 'tasmin':'degC', 'pr':'mm/d'}):
    for v, u in expected.items():
        assert ds[v].attrs.get('units') == u, f"Units for {v} do not match expected. {ds[v].attrs.get('units')}"
    print('Units match the projects conventions')

def check_tas_order(ds):

    n = int((ds.tasmin > ds.tasmax).sum())
    assert n==0, f'There are {n} cases where tasmin > tasmax.'

def sea_mask_missmatch(var, static):
    '''cells where sea mask from a variable and a static dataset do not match'''
    sea_var = var.isel(time = slice(0,365)).isnull().all('time')
    return int((sea_var != static.isnull()).sum())

def check_elevation(elev, max_m=3500):
    assert set(elev.dims)=={'lat', 'lon'}, "Elevation dataset must have dimensions 'lat' and 'lon'"
    e_min, e_max = float(elev.min()), float(elev.max())
    assert e_min >= 0 and e_max <= max_m, f'Elevation values are out of bounds [0, {max_m}]. Min: {e_min}, Max: {e_max}'
    print('Elevation values are within the expected boundaries')
