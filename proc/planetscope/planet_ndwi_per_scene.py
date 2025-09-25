
# Read in river network buffer
import geopandas as gpd
import pandas as pd


# River network buffer
# EPSG","7030;  The planescope images align with this in Qgis
riv = gpd.read_file('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/Satus_rivers_rightAfterNHD.shp')
to_crs = riv.crs
# riv = riv.set_crs("EPSG:4269", allow_override=True)#.to_crs("EPSG:4269")   #26910")#.to_crs("EPSG:4326")
riv = riv.to_crs("EPSG:32610") 
riv.to_file('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/Satus_rivers_rightAfterNHD_reproj2.shp', driver="ESRI Shapefile")


# 
mesh = gpd.read_file('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/mesh_03312025_for_Satus_m80_f4_k1.shp')
mesh = mesh.set_crs("EPSG:7030", allow_override=True).to_crs("EPSG:32610")   #26910")#.to_crs("EPSG:4326")
mesh.to_file('/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/mesh_03312025_for_Satus_m80_f4_k1_reproj.shp', driver="ESRI Shapefile")


# Select mesh polygons that intersect with the river network
river_mesh = gpd.sjoin(mesh, riv, how="inner", predicate="intersects")

# Save to file
river_mesh_fname = '/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/mesh_03312025_for_Satus_m80_f4_k1_riv2.shp'
river_mesh.to_file(river_mesh_fname)# , driver="ESRI Shapefile")


#%%---------------------------------------------------------------------------------
#  Get list of files 
# Note: these are already clipped 
import glob

# Specify the directory
outdir = "/Users/flue473/big_data/planetscope/satus_planetscope_img_clip/"

# Use glob to recursively find all .tif files
tif_files = glob.glob(f"{outdir}**/*AnalyticMS_SR_clip.tif", recursive=True)


# Take first tif file
img_fname = '/Users/flue473/big_data/planetscope/scenes/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif'




#%%-------------------------------------------------------------------------
import rioxarray as rxr
import numpy as np
import xarray as xr
import matplotlib.pyplot as plt
import earthpy.spatial as es



# Open surface reflectance image
# Select RGB NIR
plt_img = rxr.open_rasterio(img_fname, masked=True)[[5,1,3,7]]

# Read the image and mask it
img_msk = rxr.open_rasterio(img_fname.replace("AnalyticMS_SR_8b.tif", "udm2.tif"), masked=True)
# img_msk = rxr.open_rasterio(img_fname.replace("AnalyticMS_SR_clip.tif", "udm2_clip.tif"), masked=True)

# Get the first band of the mask
img_msk = img_msk[[0]]

# Repeat the mask to match the number of bands in the image
img_msk = np.vstack((img_msk, img_msk, img_msk, img_msk))

# Apply mask to the image
plt_img = plt_img.where(img_msk > 0, np.nan)
# apply the clear mask to spectral data
plt_img = xr.where(img_msk[0]!=0, plt_img, np.nan)

# Calculate NDWI
ndwi = es.normalized_diff(plt_img[1]/10000, plt_img[3]/10000)
ndwi = (plt_img[1]/10000 - plt_img[3]/10000) /  (plt_img[1]/10000 + plt_img[3]/10000)



# Add a 3rd dimension
ndwi = np.expand_dims(ndwi, axis=0)  # Expand along the first axis

# Replace values to save
out_array = plt_img[[0]] 
out_array.values = ndwi


ndwi_fname = "/Users/flue473/big_data/planetscope/ndwi_v2.tif"

# Save to file
out_array.rio.to_raster(ndwi_fname, compress="LZW")


#%%---------------------------------------------------------
from rasterstats import zonal_stats
import geopandas as gpd


# Load the polygons (GeoDataFrame)
polygons = gpd.read_file(river_mesh_fname) #"path/to/polygon.shp")

# Define the raster's path
# '/Users/flue473/big_data/planetscope/scenes/20230531_180616_91_24cc_3B_AnalyticMS_SR_8b.tif'
raster_path = ndwi_fname  



# Perform zonal statistics (e.g., mean value of raster pixels within each polygon)
# TODO: WHY THE F IS THE MULTIBAND NOT WORKING...
stats = zonal_stats(
    polygons,         # Input vector geometries (GeoDataFrame or shapefile)
    raster_path,      # Input raster file
    stats=["mean"],   # Specify the statistic(s) to compute (e.g., "mean", "max", "min")
    band=True,
    nodata_value=np.nan,
    all_touched=True,
    band_num=1  # https://pythonhosted.org/rasterstats/rasterstats.html
    # geojson_out=True  # Return output as GeoJSON-like dictionary (optional)
)

# Output the results
# for i, polygon in enumerate(polygons.itertuples()):
#     print(f"Polygon ID: {polygon.Index}, Mean: {stats[i]['mean']}")


# Convert the output into a pandas DataFrame
df = pd.DataFrame(stats)

# Optionally add IDs or geometry into the DataFrame (from original GeoDataFrame)
df["MeshID"] = polygons.MeshID  # Add polygon indices if needed
df["geometry"] = polygons["geometry"]


df.to_csv('../output/results/planetscope/ndwi/ndwi_mean_per_reach.csv', 
          sep=",", index=False, encoding="utf-8")






# #%%---------------------------------------------------- 
# # LOOPPPPP
# # NOTE: THIS DONT WORK FOR SHIT.

# from osgeo import gdal
# from osgeo import ogr


# def dump_poly(img_fname, river_mesh_fname, ifeat):
#     # New filename. Assumes input raster file has '.tif' extension
#     # Might need to change how you build the output filename
#     fname_out = img_fname.replace(".tif", f"_{int(ifeat):05}.tif")
#     # Do the actual clipping
#     g = gdal.Warp(fname_out, img_fname, format="GTiff",
#                     cutlineDSName=river_mesh_fname,
#                     cutlineWhere=f"MeshID={ifeat:d}",
#                     cropToCutline=True,
#                     warpOptions=["CUTLINE_ALL_TOUCHED=TRUE"])
#     # Return the fname just because
#     return fname_out


# gg = ogr.Open(river_mesh_fname)
# layer = gg.GetLayerByIndex(0)
# # Loop over all features
# for ifeat in layer:
#     ifeat = ifeat.GetField('MeshID')
#     fname_out = dump_poly(img_fname, river_mesh_fname, ifeat)
#     print(fname_out)




#%% Plot the NDWI

# Creating the plot extent object
# plot_extent = plotting_extent(plt_img[0], plt_img.rio.transform())

# Clip by river network mask
# ndwi = ndwi.where(river_mask > 0, np.nan)
# /Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/output/results/riv/indiv/indiv_riv_ww_0.geojson

# #%%-----------------------------------------------------------------------
# import os
# import numpy as np
# from osgeo import gdal

# ## NOTE: OPTIONS DO NOT WORK;  MAYBE EVERYTHING NEEDS TO GO INSIDE OPTIONS?
# warp_options = gdal.WarpOptions(dstSRS='EPSG:32610',
#                                 outputType=gdal.GDT_Float32,  # gdal.GDT_Byte,
#                                 options=['-overwrite'])

# # Declare outputs
# from pathlib import Path
# stem = Path(img_fname).stem
# ras_out = outdir + stem + '_clip6.tif'       # Image clipped
# # ras_out_clas = outdir + stem + '_clip_clas.tif'      #  Output classified

# basin_fname = '/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/ats/SatusMesh_80_240m/Satus_bounds.shp'
# dissolve_fname = '/Users/flue473/Downloads/1.geojson'

# ## NOTE: THIS CLIP STILL DOESN'T WORK AS SHOULD.  THE CLIPPING DOESNT WORK WITH SHAPEFILE OF MULTIPLE POLYGONS, BUT WORKS WHEN DISSOLVED OR WHEN ONLY ONE IS SELECTED. 
# result=(gdal.Warp(srcDSOrSrcDSTab=img_fname,
#                     cutlineDSName= river_mesh_fname, # dissolve_fname, #river_mesh_fname,
#                     destNameOrDestDS=ras_out,
#                     cropToCutline=True,
#                     warpOptions=["CUTLINE_ALL_TOUCHED=TRUE"],
#                     dstNodata=0))
#                     # srcNodata=0,


# result = None  # Close image
