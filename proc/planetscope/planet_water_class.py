
# Loop through images from PlanetScope and classify water pixels

#%%---------------------------------------------------------------------------------
#  Get list of files 

# Note: these are already clipped 
import glob

# Specify the directory
outdir = "/Users/flue473/big_data/planetscope/satus_planetscope_img_clip/"

# Use glob to recursively find all .tif files
tif_files = glob.glob(f"{outdir}**/*AnalyticMS_SR_clip.tif", recursive=True)


# Take first tif file
# img_fname = tif_files[2000]
img_fname = '/Users/flue473/Downloads/20200312_183116_81_106a_3B_AnalyticMS_SR.tif'



#%%-------------------------------------------------------------------------
import rioxarray as rxr
import numpy as np
import xarray as xr
import matplotlib.pyplot as plt
import earthpy.spatial as es


img_fname = '/Users/flue473/big_data/planetscope/scenes/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif'



# Open surface reflectance image
plt_img = rxr.open_rasterio(img_fname, masked=True)

# Read the image and mask it
img_msk = rxr.open_rasterio(img_fname.replace("AnalyticMS_SR_clip.tif", "udm2_clip.tif"), masked=True)

# Get the first band of the mask
img_msk = img_msk[[0]]

# Repeat the mask to match the number of bands in the image
img_msk = np.vstack((img_msk,img_msk,img_msk,img_msk))

# Apply mask to the image
plt_img = plt_img.where(img_msk > 0, np.nan)
# apply the clear mask to spectral data
plt_img = xr.where(img_msk[0]!=0, plt_img, np.nan)

# Calculate NDWI
ndwi = es.normalized_diff(plt_img[1]/10000, plt_img[3]/10000)





#%%---------------------------------------------------- 
# LOOPPPPP

from osgeo import gdal
from osgeo import ogr


def dump_poly(img_fname, river_mesh_fname, ifeat):
    # New filename. Assumes input raster file has '.tif' extension
    # Might need to change how you build the output filename
    fname_out = img_fname.replace(".tif", f"_{int(ifeat):05}.tif")
    # Do the actual clipping
    g = gdal.Warp(fname_out, img_fname, format="GTiff",
                    cutlineDSName=river_mesh_fname,
                    cutlineWhere=f"MeshID={ifeat:d}",
                    cropToCutline=True,
                    warpOptions=["CUTLINE_ALL_TOUCHED=TRUE"])
    # Return the fname just because
    return fname_out


gg = ogr.Open(river_mesh_fname)
layer = gg.GetLayerByIndex(0)
# Loop over all features
for ifeat in layer:
    ifeat = ifeat.GetField('MeshID')
    fname_out = dump_poly(img_fname, river_mesh_fname, ifeat)
    print(fname_out)




#%%-------------------------------------------
from rasterstats import zonal_stats
import geopandas as gpd


# Load the polygons (GeoDataFrame)
polygons = gpd.read_file(river_mesh_fname) #"path/to/polygon.shp")

# Define the raster's path
raster_path = '/Users/flue473/big_data/planetscope/scenes/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif'



# Perform zonal statistics (e.g., mean value of raster pixels within each polygon)
# TODO: WHY THE F IS THE MULTIBAND NOT WORKING...
stats = zonal_stats(
    polygons,         # Input vector geometries (GeoDataFrame or shapefile)
    raster_path,      # Input raster file
    stats=["mean",'min'],   # Specify the statistic(s) to compute (e.g., "mean", "max", "min")
    band=True,
    nodata_value=np.nan,
    all_touched=True,
    band_num=1
    # geojson_out=True  # Return output as GeoJSON-like dictionary (optional)
)

# Output the results
for i, polygon in enumerate(polygons.itertuples()):
    print(f"Polygon ID: {polygon.Index}, Mean: {stats[i]['mean']}")


# Convert the output into a pandas DataFrame
df = pd.DataFrame(stats)

# Optionally add IDs or geometry into the DataFrame (from original GeoDataFrame)
df["polygon_id"] = polygons.index  # Add polygon indices if needed
df["geometry"] = polygons["geometry"]

