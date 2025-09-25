

import xarray as xr
import rioxarray as rxr
import pandas as pd
import geopandas as gpd
import os
import numpy as np
import glob
import rasterio as rio
from rasterio.crs import CRS  # Import CRS



# Define projection from Daymet;  Reproject everything to this
daymet_proj = '+proj=lcc +lat_1=25 +lat_2=60 +lat_0=42.5 +lon_0=-100 +x_0=0 +y_0=0 +ellps=WGS84 +units=m +no_defs'


#----------------------------------------------------------------------------------
def reproj_and_mask_planet(planet_file, dem_file, outimg):
    
    
    # Get Planet
    with rxr.open_rasterio(planet_file) as img:

        # Read the image and mask it
        img_msk = rxr.open_rasterio(planet_file.replace("AnalyticMS_SR_8b.tif", "udm2.tif"), masked=True)
        # Get the first band of the mask
        img_msk  = img_msk.isel(band=0, drop=False)  

        # Reproject to Daymet
        img = img.rio.reproject(daymet_proj)
        img_msk = img_msk.rio.reproject(daymet_proj)

        # # Add the 'band' dimension back  as a coordinate (use it as an array, not scalar)
        img_msk = np.broadcast_to(img_msk.values, img.shape)


        # TODO: Apply the img_msk to all bands at once ?
        # Repeat the mask to match the number of bands in the image
        # TODO: Resample DEM slope mask to match image resolution and extent
        # Apply slope mask to image
        img = img.where(img_msk > 0,  55537) # np.nan)
        img = img.transpose('band', 'y', 'x')
        img.rio.write_nodata(55537, inplace=True)  # Set nodata explicitly


        # Get DEM, and warp to reprojected Planet image
        with rxr.open_rasterio(dem_file) as dem:

            # Match resolution, transform, and bounds of the target raster
            warped_dem = dem.rio.reproject_match(img)
            warped_dem = np.broadcast_to(warped_dem.values, img.shape)

            # Apply DEM mask to the Planetscope image  np.nan)
            img = img.where(warped_dem == 0, 55537).astype("uint16")

            # Save the warped raster
            # img.rio.to_raster(output_image)
            return(img)




if __name__ == "__main__":
        
    # TEST 
    planet_file = ['/Users/flue473/big_data/planetscope/scenes/GRANULE/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif'][0]
    dem_file = "../data/dem/slope_riserun_classif.tif"

    output_image = "output_warped_image.tif"


    warp_image_to_match(source_image, target_image, output_image)



# #%%----------------------------------------------------------------------------------


# # Expected S2_PLANETARY band names
# s2_band_names = ['B01_10m', 'B02_10m', 'B03_10m', 'B04_10m', 'B11_20m', 'B12_20m', 
#                 'B08_10m', 'B8A_20m', 'B05_20m', 'B06_20m', 'B07_20m']

# # Index of planet bands
# # TODO: Replace empty bands with empty arrays 
# planet_idx = [0,1,3,5,6,6,6,7,7,7,7]


# def prep_planet_for_wd(planet_file, img, outdir):


#     #%%-------------------------------------------------------------------
#     # Loop through each band and save it as an individual GeoTIFF
#     for s2_band in range(len(s2_band_names)):  # Loop over the bands (first axis of shape)

#         planet_band_index = planet_idx[s2_band]
#         s2_band_name = s2_band_names[s2_band]

#         # print(planet_band_index, s2_band_name)

#         # Select the current band 
#         planet_band  = img.isel(band=planet_band_index, drop=False)  

#         # Replace longname
#         planet_band.attrs['long_name'] = f'Band {s2_band}'

#         # # Add the 'band' dimension back  as a coordinate (use it as an array, not scalar)
#         planet_band = planet_band.expand_dims(dim={"band": [s2_band + 1]})  

#         #%%--------------------------------------------------------------
#         # Apply mask to the image
#         planet_band = planet_band.where(img_msk > 0,  -9999 ) # np.nan)
#         planet_band = planet_band.transpose('band', 'y', 'x')

#         # Replace NaN with 0
#         # planet_band = planet_band.where(~np.isnan(planet_band), other=-9999)
#         planet_band.rio.write_nodata(-9999, inplace=True)  # Set nodata explicitly

#         # Create a filename for the band
#         file_path = f"{outdir}Planet_{s2_band_name}.tif"

#         # Save the band as a GeoTIFF
#         planet_band.rio.to_raster(file_path)




# #%%------------------------------------------------------
# if __name__ == "__main__":

#     #  Open the first PlanetScope image and subset to the desired bands

#     # Get single image for testing
#     planet_imgs = ['/Users/flue473/big_data/planetscope/scenes/GRANULE/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif']

#     planet_img = planet_imgs[0]

#     # Directory containing PlanetScope images
#     indir = '/Users/flue473/big_data/planetscope/scenes/planet/PSScene-20230517_180128_85_245c/'
#     outdir = '/Users/flue473/big_data/planetscope/scenes/planet/S2PC_test/'



#%%--------------------------------------------------------------
#  TODO: Apply No Data mask

# Repeat the mask to match the number of bands in the image
# img_msk = np.vstack((img_msk, img_msk, img_msk, img_msk))

# # Apply mask to the image
# planet_band = planet_band.where(img_msk > 0, np.nan)
# # apply the clear mask to spectral data
# planet_band = xr.where(planet_band[0]!=0, planet_band, np.nan)

# TODO: Clip to river corridor 
# # Add the 'band' dimension back  as a coordinate (use it as an array, not scalar)
# planet_band = band.expand_dims(dim={"band": [s2_band + 1]})  


#%% ----------------------------------------------------------------------------------
### PREP PLANETSCOPE IMAGES - TO MATCH WATERDETECT S2 INPUT

# # Loop through each band and save it as an individual GeoTIFF
# for band_index in range(img.shape[0]):  # Loop over the bands (first axis of shape)

#     band = img.isel(band=band_index, drop=False)  # Select the current band


#     file_name = f"B{band_index + 1:02}"  # Create a filename for the band
#     # band_name = band_names[band_index]
#     band.attrs['long_name'] = band_names[band_index]  # Replace longname


#     # Correctly add "band" as a coordinate (use it as an array, not scalar)
#     band = band.expand_dims(dim={"band": [band_index + 1]})  # Add the 'band' dimension back
#     # band = band.expand_dims(dim={"band": [band_names[band_index]]})  # Add the 'band' dimension back


#     # band_path = os.path.join(outdir, band_name, '.tif')  # Full path for saving
#     file_path = f"{outdir}{file_name}.tif"

#     # Save the band as a GeoTIFF
#     band.rio.to_raster(file_path)
#     print(f"Saved {file_name} to {file_path}")


# # Set working directory
# os.chdir('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus')

# s2_img_dir = '/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/s2/s2_planetarycomp_ex'
# s2img = rxr.open_rasterio('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/s2/s2_planetarycomp_ex/B01.tif', masked=True)
# s2_img_slc = rxr.open_rasterio('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/scripts/WaterDetect/test_s2/S2A_MSIL1C_20230327T184001_N0509_R070_T11TLL_20230327T222248.SAFE/GRANULE/L1C_T11TLL_A040536_20230327T185030/IMG_DATA/T11TLL_20230327T184001_B01.jp2', masked=True)

# #######################################################################
# # Subset to: B, R, G, NIR.
# ##  THIS FOLLOWS BAND ORDER FOR PLANET_SR2 
# # sub_idx = [1,5,3,7]
# sub_idx = [0,1,3,5,6,7,7,7,7,7]
# img = img[sub_idx]

# # Subset the long_name attribute to match the selected bands
# sub_long_name = [list(img.long_name)[i] for i in sub_idx]

# # capitalized_strings = [s.capitalize() for s in strings]
# # sub_long_name = ['band1','band2','band3','band4']  # Bands for Planet_SR2
# sub_long_name = ['B02', 'B03', 'B04', 'B11', 'B12', 'B08', 'B8A', 'B05', 'B06', 'B07']  # S2_L1C
# sub_long_name = ['B2', 'B3', 'B4', 'B11', 'B12', 'B8', 'B8A', 'B5', 'B6', 'B7']  # S2_THEIA

# # Replace the long_name attribute in the image with the subsetted long_name
# img.attrs['long_name'] = sub_long_name

# # Reproject to Daymet
# reprojected = img.rio.reproject(daymet_proj)


# #%%-------------------
# # Clip to selected mesh 

# import geopandas as gpd

# # Get mesh unit
# mesh = gpd.read_file('./output/results/ats/mesh/riv_mesh_03312025_for_Satus_m80_f4_k1_seltest.shp')

# # Get bounds
# minx, miny, maxx, maxy = mesh.total_bounds

# # Clip image
# clipped_img = img.rio.clip_box(minx=minx, miny=miny, maxx=maxx, maxy=maxy)


# #%%  Insert datetime information from the image attributes
# # This is needed for irivermetrics to work properly; not needed for WaterDetect
# if (0):
#     from datetime import datetime
#     # Convert the string to a datetime object by specifying the original format
#     datetime_obj = datetime.strptime(img.attrs['TIFFTAG_DATETIME'], "%Y:%m:%d %H:%M:%S")

#     # Convert the datetime object to the desired format (YYYY-MM-DD hh:mm:ss)
#     formatted_datetime = datetime_obj.strftime("%Y-%m-%d %H:%M:%S")

#     # Add a new dimension 'time' with the formatted datetime
#     img = img.expand_dims(dim={"time": [formatted_datetime]})



# #%%----------------------------
# # Save to file


# clipped_img.rio.to_raster("/Users/flue473/big_data/planetscope/scenes/proc/2023_05_17_3B_AnalyticMS_SR_8b_clip.tif", 
#                           driver='GTiff') #, dtype='uint16')


# clipped_img.rio.to_raster("/Users/flue473/big_data/planetscope/scenes/proc/2023_05_17_3B_AnalyticMS_SR_8b_clip.jp2", 
#                           driver="JP2OpenJPEG")



