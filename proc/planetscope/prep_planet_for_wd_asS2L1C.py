

# Import necessary libraries
import xarray as xr
import rioxarray as rxr
import pandas as pd
import geopandas as gpd
import os
import numpy as np


#%%  INPUTS
# Define projection from Daymet;  Reproject everything to this
daymet_proj = '+proj=lcc +lat_1=25 +lat_2=60 +lat_0=42.5 +lon_0=-100 +x_0=0 +y_0=0 +ellps=WGS84 +units=m +no_defs'

# Set working directory
os.chdir('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus')


#%%----------------------------------------------------------------------------------
# Get list of PlanetScope images

# Directory containing PlanetScope images
indir = '/Users/flue473/big_data/planetscope/scenes/planet/PSScene-20230517_180128_85_245c/'
outdir = '/Users/flue473/big_data/planetscope/scenes/planet/PSScene-20230517_180128_85_245c/bands/'

### RENAME FILES
import glob
planet_list = glob.glob(indir + '**/**/*_SR_8b.tif', recursive=True)
### Rename the first file in the list
# directory_path, filename = os.path.split(planet_list[0])
# os.rename(current_file_name, new_file_name)



#%%------------------------------------------
#### SAVE PLANET AS SLC

# Output directory for reformatted Planet images
outdir = '/Users/flue473/big_data/planetscope/scenes/planet/S2AL1C_template/GRANULE/L1C_T11TLL_A040536_20230327T185030/IMG_DATA/'

# S2_L1C  - 10 bands
band_name = ['B02', 'B03', 'B04', 'B11', 'B12', 'B08', 'B8A', 'B05', 'B06', 'B07']  



#%%------------------------------------------------------
#  Open the first PlanetScope image and subset to the desired bands

# Get single image for testing
planet_imgs = ['/Users/flue473/big_data/planetscope/scenes/GRANULE/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif']


planet_img = planet_imgs[0]

# Read in Planet image
img = rxr.open_rasterio(planet_img, masked=True)

# Read the image and mask it
img_msk = rxr.open_rasterio(planet_img.replace("AnalyticMS_SR_8b.tif", "udm2.tif"), masked=True)
# Get the first band of the mask
img_msk = img_msk[[0]]


# Set GDAL configuration to disable .aux.xml generation when saving .jp2 files
os.environ['GDAL_PAM_ENABLED'] = 'NO'

s2_band_names = ['B01', 'B02', 'B03', 'B04', 'B05', 'B06', 'B07', 'B08', 'B8A', 'B11', 'B12']
planet_idx = [0,1,3,5,6,6,6,7,7,7,7]

#%%-------------------------------------------------------------------
# Loop through each band and save it as an individual GeoTIFF
# for band_index in range(img.shape[0]):  # Loop over the bands (first axis of shape)
for s2_band in range(len(s2_band_names)):  # Loop over the bands (first axis of shape)

    planet_band_index = planet_idx[s2_band]
    s2_band_name = s2_band_names[s2_band]

    print(planet_band_index, s2_band_name)

    # Select the current band 
    planet_band  = img.isel(band=planet_band_index, drop=False)  

     # Replace longname
    planet_band.attrs['long_name'] = s2_band_name 

    #%%--------------------------------------------------------------
    #  TODO: Apply No Data mask

    planet_band = (planet_band / planet_band.max()) * 65535  # Scale to UInt16 range


    # Repeat the mask to match the number of bands in the image
    # img_msk = np.vstack((img_msk, img_msk, img_msk, img_msk))

    # Apply mask to the image
    planet_band = planet_band.where(img_msk > 0,  np.nan)
    planet_band = planet_band.transpose('band', 'y', 'x')

    planet_band = planet_band.where(~np.isnan(planet_band), other=-999)  # Replace NaN with 0
    planet_band.rio.write_nodata(-999, inplace=True)  # Set nodata explicitly

    planet_band = planet_band.astype(np.int16)  # Convert to UInt16

    #%%--------------------------------------------------------------

    # # apply the clear mask to spectral data
    # planet_band = xr.where(planet_band[0]!=0, planet_band, np.nan)

    # TODO: Clip to river corridor 
    # # Add the 'band' dimension back  as a coordinate (use it as an array, not scalar)
    # planet_band = band.expand_dims(dim={"band": [s2_band + 1]})  
    
    # Create a filename for the band
    file_name = f"T11TLL_20230327T184001_{s2_band_name}"  
    file_path = f"{outdir}{file_name}.jp2"

    # # Save the band as a GeoTIFF
    planet_band.rio.to_raster(file_path)
    # planet_band.rio.to_raster(file_path, driver="JP2OpenJPEG", dtype="int32")

    print(f"Saved {file_name} to {file_path}")


