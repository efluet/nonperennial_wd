


# https://stackoverflow.com/questions/16495298/how-to-apply-a-mask-from-one-array-to-another-array
# Apply mask to all layers in arrays
def apply_mask_to_all(mask, *arrays):
    assert all([arr.shape == mask.shape for arr in arrays]), "All Arrays need to have the same shape as the mask"
    return tuple([arr[mask] for arr in arrays])



# /------------------------------------------------------------------------------#
# / Speckle filter
# https://pyradar-tools.readthedocs.io/en/latest/examples.html#example-of-filtros
from scipy.ndimage.filters import uniform_filter
from scipy.ndimage.measurements import variance

def lee_filter(img, size):
    img_mean = uniform_filter(img, (size, size))
    img_sqr_mean = uniform_filter(img ** 2, (size, size))
    img_variance = img_sqr_mean - img_mean ** 2

    overall_variance = variance(img)

    img_weights = img_variance / (img_variance + overall_variance)
    img_output = img_mean + img_weights * (img - img_mean)
    return img_output



#------------------------------------------------------------------------------
#------------------------------------------------------------------------------
#------------------------------------------------------------------------------
def prep_umbra(ras_in, shp_in, outdir):  #, ras_out, ras_out_clas):

    import os
    import numpy as np
    from osgeo import gdal
    import rioxarray
    # print(os.getcwd())

    # Declare outputs
    from pathlib import Path
    stem = Path(ras_in).stem
    ras_out = outdir + stem + '_clip.tif'       # Image clipped
    ras_out_clas = outdir + stem + '_clip_clas.tif'      #  Output classified

    #------------------------------------------------------------------------------
    # CLIP Umbra with river buffer- GDAL WARP

    ## NOTE: OPTIONS DO NOT WORK;  MAYBE EVERYTHING NEEDS TO GO INSIDE OPTIONS?
    warp_options = gdal.WarpOptions(dstSRS='EPSG:4326',
                                    outputType=gdal.GDT_Byte,
                                    options=['-overwrite'])

    result=(gdal.Warp(srcDSOrSrcDSTab=ras_in,
                      cutlineDSName=shp_in,
                      destNameOrDestDS=ras_out,
          cropToCutline=True,
          srcNodata=0,
          dstNodata=255))
          # options=warp_options)) #**kwargs)

    result = None  # Close image

    #---------------------------------------------------------------
    # PROCESS UMBRA IMAGE
    data = rioxarray.open_rasterio(ras_out)#, masked=True)
    # mask = data_o.rio.nodata

    data = data.astype(np.float32)
    band = data.isel(band=0).values
    # band = np.ma.masked_where(band==0, band)

    band = 10 * np.log10(band)  # Convert to decibels
    band = lee_filter(band, 5)  # Apply speckle filter

    # band = band.filled(-999) #np.nan)
    # 10 * np.log10(mask)
    band = np.ma.masked_where(band==24.065401, band)

    band.mask = True
    # Replace the array of values
    # data.values = band.reshape((1, band.shape[0], band.shape[1]))
    # band = np.ma.masked_array(band, mask=mask)
    data.data[0] = band
    # band = None
    # np.nanmax(data)

    ### Apply mask from input
    # mask = np.isnan(data_array)
    # Apply the mask using masked_array

    #     # Set nodata value (255 into float)
    data.rio.write_nodata(24.065401077270508, inplace=True)

    #-----------------------------------------------------
    import numpy as np
    import xarray as xr
    import rioxarray
    import matplotlib.pyplot as plt
    from skimage.segmentation import slic
    from skimage import segmentation, color
    from skimage.filters import threshold_otsu, threshold_niblack, threshold_sauvola


    # Read in image
    # data = rioxarray.open_rasterio(ras_out).isel(band=0)  # Select first band

    data = data.isel(band=0)  # Select first band
    img = data.copy()
    segm = data.copy()
    binary  = data.copy()

    ### SLIC SUPERPIXEL
    # at S32, n_segments=50000 was 6x6 pixels
    label = slic(data, n_segments=100000,
                 compactness=0.1,
                 max_num_iter=20,
                channel_axis=None,
                enforce_connectivity=True,
                convert2lab=True)

    # Average values per superpixel-labels
    segm.values[:] = color.label2rgb(label, data.values, kind='avg')[:,:,0]


    #%% Otsu's threshold
    # from skimage.filters import threshold_otsu
    # thresh = threshold_otsu(np.array(superpixels))  # get threshold
    # binary.values[:] = superpixels < thresh     # Apply threshold

    # 10th Percentile &     # Threshold the image to get the lower percentile pixel values
    threshold_value = np.percentile(segm.values[:], 5)
    binary.values[:] = segm.values[:] <= threshold_value


    # Stack bands
    updated_data = xr.concat([data, segm, binary], dim='band')

    # Save processed image file
    updated_data.rio.to_raster(ras_out_clas, dtype='float32', overwrite=True)

    # np.ma.masked_where(updated_data >= 24.065400, updated_data)
    # apply_mask_to_all(m, updated_data)

    #  Delete temporary clipped file
    if os.path.exists(ras_out):
        os.remove(ras_out)


    #------------------------------------------------------------------------------
    # CLIP Umbra with river buffer- GDAL WARP

    result=(gdal.Warp(srcDSOrSrcDSTab=ras_out_clas,
                      cutlineDSName=shp_in,
                      destNameOrDestDS=ras_out_clas,
                      cropToCutline=True))

    result = None  # Close image


    return(updated_data)
