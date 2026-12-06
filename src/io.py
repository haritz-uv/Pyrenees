def save_to_netcdf(ds, out, chunksizes=None):
    '''xarray.dataset to .nc, creates folder if non existant.
    '''
    out.parent.mkdir(parents=True, exist_ok=True)
    encoding = {}
    for v in ds.data_vars:
        enc = {"zlib": True, "complevel": 4}
        if chunksizes is not None and ds[v].ndim == len(chunksizes):
            enc["chunksizes"] = chunksizes
        encoding[v] = enc
    ds.to_netcdf(out, encoding=encoding)