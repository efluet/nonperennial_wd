# Process UMBRA images



# Function reading in UMBRA tiff DATA
def prep_umbra(fname):
    from osgeo import gdal, osr
    ds = gdal.Open(fname)

    # ds.RasterCount
    # ds.GetProjection()

    # print(ds.GetProjection())
    metadata = ds.GetMetadata()
    nodata = ds.GetRasterBand(1).GetNoDataValue()

    ### GET BAND
    band = ds.GetRasterBand(1)
    data = ds.ReadAsArray()
    print(data.shape)

    ### Get extent
    gt = ds.GetGeoTransform()
    ys, xs = data.shape
    ulx, xres, _, uly, _, yres = gt
    extent = [ulx, ulx + xres * xs, uly, uly + yres * ys]

    # extent = ds.GetGeoTransform()
    # print(ds.GetGeoTransform())

    # print(extent)
    # print('extent=[xmin, xmax, ymin, ymax]')
    # tbounds = [extent[0],extent[1],extent[3],extent[2]]

    # print('xmin, ymin, xmax, ymax')
    # tbounds = [extent[0],extent[3],extent[1],extent[2]]
    tbounds = extent

    ### Convert from linear to decibels
    data = 10 * np.log10(data)

    # Compute Otsu's threshold
    from skimage.filters import threshold_otsu

    data = data.astype(np.float32)

    data = lee_filter(data, 4)
    thresh = threshold_otsu(data)

    # Apply thresholding to obtain binary image
    binary_data = data < thresh
    # print(binary_data)

    #### Save to file  ---------------------------------
    # Create GeoTIFF file
    driver = gdal.GetDriverByName('GTiff')
    dataset = driver.Create('../output/results/umbra/wc2.tif', data.shape[0], data.shape[1], 2,
                            gdal.GDT_UInt16)  # GDT_Float32)

    # Write array data to GeoTIFF band
    band = dataset.GetRasterBand(1)
    band.WriteArray(data)
    band.WriteArray(binary_data)

    dataset.SetProjection(ds.GetProjection())
    # Set geotransform and SRS
    dataset.SetGeoTransform(gt)  # (xmin, pixel_width, 0, ymax, 0, pixel_height))
    # dataset.SetProjection(ds.GetGeoTransform)

    # Close output dataset
    dataset.FlushCache()
    dataset = None

    print('finish')

    ####  ADD CLIP OF UMBRA WITH FLOWLINE BUFFER
    # WITH GDAL


    return (data, tbounds, binary_data, ds.GetGeoTransform(), ds.GetProjection())  # X_cluster)


# --------------------------------
### RUN UMBRA PREP

WC2, WC2_extent, WC2_c, WC2_transform, WC2_proj = prep_umbra('../data/umbra/S30R/2024-05-08-18-37-49_UMBRA-08_MM.tif')





# S63, S63_extent, S63_c = prep_umbra('../data/umbra/S63/2024-05-08-05-20-59_UMBRA-04_MM.tif')
# S30, S30_extent, S30_c = prep_umbra('../data/umbra/S31/2024-05-08-05-32-45_UMBRA-08_MM.tif')
# S31R, S31R_extent, S31R_c = prep_umbra('../data/umbra/S30R/2024-05-08-18-37-49_UMBRA-08_MM.tif')
# S30_extent = [S30_extent[1],S30_extent[0],S30_extent[2],S30_extent[3]]
# images = [WC2, S30, S63, S31R]
# extents = [WC2_extent, S30_extent, S63_extent, S31R_extent]



# # import gdal
# import numpy as np
# import pandas as pd
# import geopandas as gpd
# import geojson
# import os
# print(os.getcwd())
# from osgeo import gdal, gdal_array
# from sklearn import cluster
# from matplotlib import pyplot as plt
# from osgeo import gdal, osr