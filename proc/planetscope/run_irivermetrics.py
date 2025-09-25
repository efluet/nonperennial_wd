

# #%% ----------------------------------------------------------------------------------
# ### irivermetrics

# # Path to a directory containing multispectral images (e.g., TIFF files)
# input_img = img #'/Users/flue473/big_data/planetscope/scenes/planet/PSScene-20230517_180128_85_245c/assets/ortho_analytic_8b_sr'

# # Path to the river corridor extent shapefile (.shp)
# r_lines = "output/results/riv/nhd/rivers_simplified_status.shp"

# # Path to the WaterDetect configuration (.ini) file (use None for default parameters)
# ini_file = None #"path/to/WaterDetect.ini"

# # Path to the output directory
# outdir = "/output/results/planetscope/waterdetect"

# # Buffer distance (in meters) to extend the river corridor extent
# buffer = 10 # Adjust as needed
# # Image file extension (e.g., '.tif')
# img_ext = '.tif'
# # Number of regular bands to use for processing (use None for default)
# reg = None #Adjust as needed
# # Maximum number of clusters for clustering (use None for default)
# max_cluster = None #Adjust as needed

# # Whether to export water masks as GeoTIFF files (True or False)
# export_tif = True
# # Whether to return a DataArray with results
# return_da_array = False



# ###  Generate a DataArray containing water masks based on the specified parameters
# da_wmask = waterdetect_batch(input_img, r_lines, ini_file=None, outdir=None, 
#                              buffer=10, img_ext='.tif', reg=None, max_cluster=None, export_tif=True, return_da_array=False)

