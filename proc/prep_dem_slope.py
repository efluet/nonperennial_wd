


# Compute slope on USGS 3DEP DEM

import rioxarray
import richdem as rd
import numpy as np

# File paths
input_dem =         "/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/dem/USGS_13_n47w121_20250813.tif"
output_slope_file = "../data/dem/slope_riserun_classif.tif"


# Step 2: Calculate slope using RichDEM
rd_dem = rd.LoadGDAL(input_dem)         # Load DEM into RichDEM format
slope = rd.TerrainAttribute(rd_dem, attrib='slope_riserun') # Calculate slope in degrees
# slope_degrees

# Step 3: Classify slope above/below 15%
slope_classification = (slope > 15000).astype(np.float64) # np.int8)  # Above 15% as 1, below as 0

# slope_classification = slope

# Step 4: Save classified slope as GeoTIFF
classified_slope = dem.copy()  # Copy DEM metadata
classified_slope.values = slope_classification

# Set the nodata value explicitly
classified_slope.rio.write_nodata(-999999.0, inplace=True)

# classified_slope.rio.nodata = -999999.0  # Set nodata value
# dem .rio.nodata

del classified_slope.attrs["_FillValue"]
# classified_slope.values = np.where(classified_slope.values == -999999.0, -9, classified_slope.values)  # Replace -9999 with -9
# classified_slope.rio.write_nodata(-999999.0, inplace=True)  # Update nodata value in metadata

classified_slope.rio.to_raster(output_slope_file)

print(f"Classified slope saved to: {output_slope_file}")
