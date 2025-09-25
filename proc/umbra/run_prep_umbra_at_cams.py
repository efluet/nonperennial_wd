
from skimage.measure import regionprops
from skimage import io, measure
from skimage import measure


# Import function that process UMBRA images
# The bands in the return are: data, segm, binary

from umbra.fcn_prep_umbra import prep_umbra


#---------------------------------------
# S31
shp_in = '../output/results/riv/satus_riv_bug_sel.shp'
ras_in = '../data/umbra/S31/2024-05-08-05-32-45_UMBRA-08_MM.tif'
outdir = '../output/results/umbra/S31/'
s31 = prep_umbra(ras_in, shp_in, outdir)


#%%  S32 - 2024-05-08
shp_in = '../output/results/riv/satus_riv_buf_sel_s32.shp'
ras_in = '../data/umbra/S32/2024-05-08-18-37-45_UMBRA-07_MM.tif'
outdir = '../output/results/umbra/S32/'
s32 = prep_umbra(ras_in, shp_in, outdir)



#%%  S32 - 2024-10-20
shp_in = '../output/results/riv/satus_riv_buf_sel_s32.shp'
ras_in = '../data/umbra/S32/2024_10_20/SkyFi_2442T6D8-1_2024-10-20_0536Z_SAR_VERY-HIGH_Washington-USA.tif'
outdir = '../output/results/umbra/S32/'
s32 = prep_umbra(ras_in, shp_in, outdir)






###----------------------------------------
# S30R
shp_in = '../output/results/riv/satus_riv_buf_s30r.geojson'
ras_in = '../data/umbra/S30R/2024-05-08-18-37-49_UMBRA-08_MM.tif'
outdir = '../output/results/umbra/S30R/'
s30r = prep_umbra(ras_in, shp_in, outdir)


###----------------------------------------
# # S63
shp_in = '../output/results/riv/satus_riv_buf_s63.geojson'
ras_in = '../data/umbra/S63/2024-05-08-05-20-59_UMBRA-04_MM.tif'
outdir = '../output/results/umbra/S63/'
s30r = prep_umbra(ras_in, shp_in, outdir)


###----------------------------------------
# WC2
shp_in = '../output/results/riv/satus_riv_buf_wc2.geojson'
ras_in = '../data/umbra/WC2/2024-05-07-18-47-59_UMBRA-08_MM.tif'
outdir = '../output/results/umbra/WC2/'
s30r = prep_umbra(ras_in, shp_in, outdir)








#------------------------------------------------------------------------------
# Plotting value histogram

plt.hist(band, bins=30, edgecolor='black')
plt.title('Value Distribution')
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()

# Plot the DataArray as an image
import matplotlib.pyplot as plt
plt.imshow(segm, cmap='viridis')  # Adjust the colormap ('viridis', 'gray', etc.) as needed
plt.colorbar()  # Optionally add a colorbar
plt.show()












# regions = measure.regionprops(segm.values, intensity_image=data.values)
# # regions is a list, with each entry a RegionProperty object representing a superpixel. You can query the region properties as follows:
#
# print([r.area for r in regions])
# print([r.mean_intensity for r in regions])

####
# window_size = 25
# thresh_niblack = threshold_niblack(data, window_size=window_size, k=0.8)
# # thresh_sauvola = threshold_sauvola(image, window_size=window_size)
# # binary_data
# segm.values[:] = data > thresh_niblack



# def paint_region_with_avg_intensity(rp, mi):
#     for i in range(rp.shape[0]):
#         img[rp[i][0]][rp[i][1]] = mi

# superpixels = superpixels[:,:,0]

# for i in range(1):
# regions = regionprops(label, intensity_image=img[:,:])
# for r in regions:
#     paint_region_with_avg_intensity(r.coords, int(r.intensity_mean))

# label=segmentation.slic(img,compactness=10, n_segments=1000)

# def mean_image(image,label):
#
#     im_rp=image.reshape((image.shape[0]*image.shape[1],image.shape[2]))
#     sli_1d=np.reshape(label,-1)
#     uni=np.unique(sli_1d)
#     uu=np.zeros(im_rp.shape)
#     for i in uni:
#         loc=np.where(sli_1d==i)[0]
#         #print(loc)
#         mm=np.mean(im_rp[loc,:],axis=0)
#         uu[loc,:]=mm
# oo=np.reshape(uu,[image.shape[0],image.shape[1],image.shape[2]]).astype('uint8')
# cv2.imshow('img',oo)




# ###################################
# ds = gdal.Open(ras_out)
# img = np.array(ds.GetRasterBand(1).ReadAsArray())
# img=band
# size=4
# img_mean = uniform_filter(img, (size, size))
# # img_mean = uniform_filter(img, size)
# img_sqr_mean = uniform_filter(img ** 2, (size, size))
# img_variance = img_sqr_mean - img_mean ** 2
#
# overall_variance = variance(img)
#
# img_weights = img_variance / (img_variance + overall_variance)
# img_output = img_mean + img_weights * (img - img_mean)
#
# # prep_umbra(ras_out, 'umbra_wc2_processed.tif')
# #--------------------------------------------------------
# def prep_umbra(fname, outfname):
#     from osgeo import gdal, osr
#     ds = gdal.Open(fname)
#
#     # ds.RasterCount
#     # ds.GetProjection()
#
#     # print(ds.GetProjection())
#     metadata = ds.GetMetadata()
#     nodata = ds.GetRasterBand(1).GetNoDataValue()
#
#     ### GET BAND
#     band = ds.GetRasterBand(1)
#     data = ds.ReadAsArray()
#     print(data.shape)
#
#     nodata_value = band.GetNoDataValue()
#
#     # Apply the mask
#     if nodata_value is not None:
#         mask = data == nodata_value
#         masked_data = np.ma.masked_array(data, mask=mask)
#     else:
#         masked_data = data  # No nodata value, no masking applied
#
#     ### Get extent
#     gt = ds.GetGeoTransform()
#     ys, xs = data.shape
#     ulx, xres, _, uly, _, yres = gt
#     extent = [ulx, ulx + xres * xs, uly, uly + yres * ys]
#
#     # extent = ds.GetGeoTransform()
#     # print(ds.GetGeoTransform())
#
#     # print(extent)
#     # print('extent=[xmin, xmax, ymin, ymax]')
#     # tbounds = [extent[0],extent[1],extent[3],extent[2]]
#
#     # print('xmin, ymin, xmax, ymax')
#     # tbounds = [extent[0],extent[3],extent[1],extent[2]]
#     tbounds = extent
#     # print(tbounds)
#
#     ### Convert from linear to decibels
#     data = data.astype(np.float32)
#     data = 10 * np.log10(data)
#
#     # Compute Otsu's threshold
#     from skimage.filters import threshold_otsu
#
#
#     data = lee_filter(data, 4)
#     thresh = threshold_otsu(data)
#
#     # Apply thresholding to obtain binary image
#     binary_data = data < thresh
#     # print(binary_data)
#
#     #### Save to file  ---------------------------------
#     # Create GeoTIFF file
#     driver = gdal.GetDriverByName('GTiff')
#     dataset = driver.Create('../output/results/umbra/'+ outfname, data.shape[0], data.shape[1], 2,
#                             gdal.GDT_UInt16)  # GDT_Float32)
#
#     # Write array data to GeoTIFF band
#     band = dataset.GetRasterBand(1)
#     band.WriteArray(data)
#     band.WriteArray(binary_data)
#
#     dataset.SetProjection(ds.GetProjection())
#     # Set geotransform and SRS
#     dataset.SetGeoTransform(gt)  # (xmin, pixel_width, 0, ymax, 0, pixel_height))
#     # dataset.SetProjection(ds.GetGeoTransform)
#
#     dataset.FlushCache()
#     dataset = None
#
#     return (data, tbounds, binary_data, ds.GetGeoTransform(), ds.GetProjection())  # X_cluster)



#
# img=data.values[1,,]
# size=4
# img_mean = uniform_filter(img, (size, size))
# img_sqr_mean = uniform_filter(img ** 2, (size, size))
# img_variance = img_sqr_mean - img_mean ** 2
#
# overall_variance = variance(img)
#
# img_weights = img_variance / (img_variance + overall_variance)
# img_output = img_mean + img_weights * (img - img_mean)