


# Download Planet images


import ... ... 



### RENAME FILES
planet_list = glob.glob(indir + '**/**/*_SR_8b.tif', recursive=True)



#  Loop through Planet scenes in a directory


    # Prep Planetscope images for WD
        # -  Mask with UDM2
        # -  Mask with DEM slope
        # -  Reproject to Daymet (same as ATS)
        # -  Mask to DEM slope???
        # -  Subset bands to match S2_PLANETARY
        # -  Rename bands to match S2_PLANETARY
        # -  Save as individual GeoTIFFs 



    #  Run WD on each prepped scene


    # Extract fraction of the water mask in each river mesh polygon
    # Also valid imagery coverage
    # Also clusters for vegetation, dry soil?

    # Join the mesh water fraction back to the 


    
#%%  PLOTS
# Plot time series of WD water fraction at camera locations
# Comparison vs ATS


