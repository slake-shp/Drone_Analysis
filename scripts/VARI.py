import rasterio
import numpy as np

with rasterio.open("orthomosaic.tif") as src:
    red = src.read(1).astype(float)
    green = src.read(2).astype(float)
    blue = src.read(3).astype(float)

    vari = (green - red) / (green + red - blue)

    vari = np.nan_to_num(vari, nan=-9999)

    profile = src.profile
    profile.update(
        dtype=rasterio.float32,
        count=1,
        nodata=-9999
    )

    with rasterio.open("vari.tif", "w", **profile) as dst:
        dst.write(vari.astype(rasterio.float32), 1)

print("VARI created")