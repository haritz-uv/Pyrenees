import numpy as np

def check_same_grid(a,b):
    '''assert equal grid coordinates for two xarray datasets'''
       
    assert np.array_equal(a.lat.values, b.lat.values), F"Latitude coordinates do not match, lat: {a.lat.values.size} , lon: {b.lat.values.size} "
    assert np.array_equal(a.lon.values, b.lon.values), F"Longitude coordinates do not match, lon: {a.lon.values.size} , lon: {b.lon.values.size} "
    
def check_units(ds, expected = {'tasmax':'degC', 'tasmin':'degC', 'pr':'mm/d'}):
    for v, u in expected.items():
        assert ds[v].attrs.get('units') == u, f"Units for {v} do not match expected. {ds[v].attrs.get('units')}"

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
