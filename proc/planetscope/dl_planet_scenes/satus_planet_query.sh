# https://planet-sdk-for-python-v2.readthedocs.io/en/latest/cli/cli-data/#asset-activation-and-download

# Create filter and save to json file
planet data filter  \
 --date-range acquired gte 2022-01-01 \
 --date-range acquired lte 2023-12-31 \
 --asset ortho_analytic_4b_sr \
 --range cloud_percent lt 10 \
 --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json > s32_filter.json

 
# Notes on geometry: flowline polygons are in UTM projection
# Using large polygon >500 vertices creates timeout error (i think).

 # --geom ./satus_points/s32_point.json > s32_filter.json
 # --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32.json > s32_filter.json
 # --geom ./satus_clip_aoi/satus_bbox.json > bbox_filter.json
 # --geom ./satus_clip_aoi/satus_bbox.json > bbox_filter.json
 # --geom ./satus_points/wc2_point.geojson > filter.json
 # --geom ./satus_clip_aoi/satus_huc_outline.json  > satus_filter.json



#================================================================================
# Combine filter and search together 
planet data filter  \
 --date-range acquired gte 2023-01-01 \
 --date-range acquired lte 2023-10-31 \
 --asset ortho_analytic_4b_sr \
 --range cloud_percent lt 10 \
 --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json > s32_filter.json | \
 planet data search --limit 0 PSScene --filter - > s32_search_output4.json


#================================================================================
# Fix ID list
id_list=$(jq .id s32_search_output4.json)
#Removing double quotes using the ‘tr’ command
id_list=$(echo "$id_list" | tr -d "'\""| tr '\n' ',')
# Remove the last comma
id_list=${id_list%?}


# Make order request;  this has a limit of 500 'bundles' at a time on this license.
# Also creates the order at the same time
planet orders request \
    --item-type PSScene \
    --bundle analytic_sr_udm2 \
    --clip ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json \
    --name s32_fline_2023 \
    --archive-type zip \
    --single-archive \
    $id_list \
    | planet orders create -



#================================================================================

# Print list of orders
planet orders list | jq -rs '.[] | "\(.id) \(.created_on) \(.state) \(.name)"'

#================================================================================
# Get order id from last order
orderid=$(planet orders list --limit 1 | jq -r .id)

# Make new directory
mkdir psscene2023

planet orders wait $orderid
planet orders download $orderid --directory psscene2023 --checksum MD5  # Exectue checksum on dowloads


# Create an order and download when ready¶
# You can then combine these all into one call, to create the order and download it when it’s available:
# id=`planet orders create request-1.json | jq -r '.id'` && \
#     planet orders wait $id && planet orders download $id


#================================================================================
# Fetch the image metadata info  using the filter and  save it to json
# This is used to explore the imagery available
# pretty
planet data search --limit 0 --pretty PSScene --filter s32_filter.json > ./search/s32_psscene_pretty.json
# not pretty
planet data search --limit 10 PSScene --filter bbox_filter.json > ./search/satus_psscene.json
planet data search --limit 10 PSScene --filter filter.json > ./search/satus_psscene.json


# Request an single asset be prepared then wait to download
planet data asset-wait PSScene 20200313_183146_26_1069 ortho_analytic_4b_sr && \
planet data asset-download PSScene 20200313_183146_26_1069 ortho_analytic_4b_sr


satus_filter.json - | jq .id 


planet data filter | planet data search --filter satus_filter.json - | jq -r .id 

planet data filter | planet data search PSScene --limit 1 --filter - | jq -r .id 








# | planet data search-create PSScene --name 'my saved search' --filter -

# planet data filter  \
#  --date-range acquired gte 2020-01-01 \
#  --date-range acquired lte 2020-12-31 \
#  --asset ortho_analytic_4b_sr \
#  --range cloud_percent lt 40 \
#  --geom ./satus_clip_aoi/satus_huc_outline.json \
#  | planet data search-create PSScene --name 'my saved search' --filter -


# --clip geometry.geojson \
# --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl.json  > satus_filter.json
# --geom ./satus_creek/satus_points/wc2_point.geojson > filter.json
# planet data filter --permission --std-quality > filter.json
# planet data search PSScene --filter ./satus_creek/satus_points.json
# planet data filter --geom ./satus_creek/satus_points/wc2_point.json
# planet data filter --range cloud_percent lt 10 > filter.json
# planet data search PSScene --filter filter.json > recent-psscene.json
# planet data search --pretty PSScene --filter filter.json > recent-psscene.json
# --range cloud_percent lt 10 
# --asset ortho_analytic_8b_sr \
# --format json | jq '.features[] | .id' > search_results.txt
