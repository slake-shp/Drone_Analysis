import rasterio
import numpy as np

with rasterio.open("multispectral.tif") as src:
    red = src.read(3).astype(float)
    nir = src.read(4).astype(float)

ndvi = (nir - red) / (nir + red)

with rasterio.open(
    "ndvi.tif",
    "w",
    driver="GTiff",
    height=ndvi.shape[0],
    width=ndvi.shape[1],
    count=1,
    dtype=ndvi.dtype,
    crs=src.crs,
    transform=src.transform
) as dst:
    dst.write(ndvi, 1)
