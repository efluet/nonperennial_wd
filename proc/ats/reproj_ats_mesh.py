
# NHD and ATS mesh in EPSG:4269 - NAD83  ? ()
# Planetscope image in:  EPSG:32610 - WGS 84 / UTM zone 10N 
# EPSG:4326: WGS84 coordinate system in Latitude/Longitude (degrees).
# EPSG:32610: UTM Zone 10N with meters, based on WGS84.
# EPSG:26910: UTM Zone 10N with meters, based on NAD83.
# EPSG:9802  - Lambert Conic Conformal (2SP)
#  NHD is in:  EPSG:4269 - NAD83


# Read in river network buffer
import geopandas as gpd
import pandas as pd

# Define projection from Daymet;  Reproject everything to this
daymet_proj = '+proj=lcc +lat_1=25 +lat_2=60 +lat_0=42.5 +lon_0=-100 +x_0=0 +y_0=0 +ellps=WGS84 +units=m +no_defs'

#%%---------------------------------------------------------------
# Reproject river network

riv = (
    gpd.read_file('../data/ats/SatusMesh_80_240m/Satus_rivers_rightAfterNHD.shp')
    .to_crs("EPSG:32610")
    )

riv.to_file('../output/results/ats/mesh/Satus_rivers_rightAfterNHD_reproj.shp', driver="ESRI Shapefile")


#%%---------------------------------------------------------------
# Reproject the mesh

mesh = (
    gpd.read_file('../data/ats/SatusMesh_80_240m/mesh_03312025_for_Satus_m80_f4_k1.shp')
    .set_crs(daymet_proj, allow_override=True)
    .to_crs("EPSG:32610")
    )

mesh.to_file('../output/results/ats/mesh/mesh_03312025_for_Satus_m80_f4_k1.shp', driver="ESRI Shapefile")


#%%---------------------------------------------------------------
# Filter to mesh units of rivers

# Select mesh polygons that intersect with the river network
river_mesh = gpd.sjoin(mesh, riv, how="inner", predicate="intersects")

# Save to file
rm_fname = '../output/results/ats/mesh/riv_mesh_03312025_for_Satus_m80_f4_k1.shp'
river_mesh.to_file(rm_fname, driver="ESRI Shapefile")



#%%---------------------------------------------------------------
# Filter riv mesh to those closes to camera points



#%%---------------------------------------------------------
#  Get camera locations

daymet_proj = '+proj=lcc +lat_1=25 +lat_2=60 +lat_0=42.5 +lon_0=-100 +x_0=0 +y_0=0 +ellps=WGS84 +units=m +no_defs'

cam_pts = (gpd.read_file('../data/satus_points/satus_points.json')  
           .to_crs("EPSG:32610")  # Reproject
            )


# Select mesh polygons that intersect with the river network
cam_river_mesh = gpd.sjoin_nearest(river_mesh, cam_pts, how="inner")

# Save to file
crm_fname = '../output/results/ats/mesh/cam_riv_mesh_03312025_for_Satus_m80_f4_k1.shp'
river_mesh.to_file(crm_fname, driver="ESRI Shapefile")