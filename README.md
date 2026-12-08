# Introduction

Climate impact studies in mountain regions need information at scales of a few kilometres, where elevation, slope and aspect control temperature and precipitation. Global climate models (GCMs) solve the equations of atmospheric, oceanic and land-surface dynamics to simulate the climate system and project its response to greenhouse gas forcing [1], To make global simulations computationally feasible, they use grids of 100-200km. The model HadGEM2-ES, for example, has a resolution of 1.875º x 1.25º, about 140 km over northern Spain. At that resolution, the Pyrenees appear as a smooth ridge.

## Downscaling

**Downscaling** bridges the gap between global and local scales. Dynamical downscaling nests a regional climate model inside the GCM. It resolves small-scale physics explicitly, but it inherits the biases of the driving model and is computationally expensive. By contrast, statistical downscaling is computationally efficient. It involves deriving empirical relationships linking large-scale atmospheric variables (predictors) and local/regional climate variables (predictands). However, it assumes that the relationships calibrated on the historical climate remain valid in the future.

## Methodology

This project applies the **Multivariate Adaptive Constructed Analogs (MACA)** method (Abatzoglou & Brown, 2012) to downscale daily maximum temperature, minimum temperature and precipitation over the Pyrenees, from the GCM grid (~140 km) to the 0.1° (~10 km) grid of the E-OBS observational dataset (Cornes et al., 2018). MACA combines quantile-mapping bias correction with a constructed-analogs step. The analogs are fine-scale observed patterns, so the downscaled fields inherit realistic spatial structure from real observations.

## Data

- HadGEM2-ES historical r1i1p1, daily tasmax/tasmin/pr, 1909–2005 (CMIP5, Copernicus CDS)
- E-OBS v34.0e, 0.1°, ensemble mean (reference observations)
Domain: 40–46°N, 5°W–6°E. See `data/README.md`.

## Method

1. Bias correction (quantile mapping, ±15-day moving window)
2. Constructed analogs at coarse scale
3. Apply analog weights to fine-scale E-OBS
4. Fine-scale bias correction
Calibration 1950–1980, validation 1981–2005.

# Reproduce
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_gcm.py
python scripts/download_eobs.py
then run notebooks/ in order.

## Status
Data acquisition done; bias correction in progress.