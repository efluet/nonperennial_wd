# Notes on geometry: flowline polygons are in UTM projection
# Using large polygon >500 vertices creates timeout error (i think).

# https://planet-sdk-for-python-v2.readthedocs.io/en/latest/cli/cli-data/#asset-activation-and-download

# Create filter and save to json file
#. Paths set from scripts
cd ../output/results/satus/

#================================================================================
# Create filter
planet data filter  \
 --date-range acquired gte 2023-01-01 \
 --date-range acquired lte 2023-12-31 \
 --asset ortho_analytic_4b_sr \
 --range cloud_percent lt 10 \
 --geom satus_riv_bbox.geojson > satus_riv_bbox_planet_filter.json


#================================================================================
### Print annual count, Reusing the filter
planet data stats PSScene --filter satus_riv_bbox_planet_filter.json --interval year

#================================================================================
### Run image search, reusing filter
planet data search --limit 0 --pretty PSScene --filter satus_riv_bbox_planet_filter.json > satus_riv_bbox_planet_search.json

#================================================================================
# Fix ID list
id_list=$(jq .id satus_riv_bbox_planet_search.json)
#Removing double quotes using the ‘tr’ command
id_list=$(echo "$id_list" | tr -d "'\""| tr '\n' ',')
# Remove the last comma
id_list=${id_list%?}


# Write IDs TO FILE
# printf "%s\n" "${id_list[@]}" > planet_img_ids.txt
printf "${id_list[@]}" > planet_img_ids.txt

# SPLIT LIST INTO 500 BUNDLES
python3 ../../../scripts/split_search_500bundles.py



#================================================================================
#. Loop and run query
# for FILE in ./subfiles/*; do print $FILE cat $FILE; done

directory="subfiles"

# Loop through  files in the directory
for file in "$directory"/*; do
    # Check if the file is a regular file
    if [ -f "$file" ]; then
        # Print the file name
        echo "File: $file"
        
        # Print the file content
        echo "Content:"
        # cat "$file"
        content=$(<"$file")
        echo $content

        # Make order request;  this has a limit of 500 'bundles' at a time on this license.
        # Also creates the order at the same time
        planet orders request \
            --item-type PSScene \
            --bundle analytic_sr_udm2 \
            --clip ./satus_riv_buf.geojson \
            --name "$file" \
            --archive-type zip \
            --single-archive \
            $content \
            | planet orders create -

    fi
done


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




#================================================================================
# PlanetDownloader on individual reaches

directory="../../output/results/satus/riv/indiv"

# Loop through geojson files for each reach in the directory
for file in $directory/*_99*; do
# for file in $directory/*; do
    # Check if the file is a regular file
    if [ -f "$file" ]; then
        # Print the file name
        echo "File: $file"

        # List image ids matching search
        python planetdownloader list_ids \
            --geojson $file \
            --itemtype PSScene \
            --bundle analytic_sr_udm2 \
            --start 2023-01-01 \
            --end 2023-12-31 \
            --maxclouds 0.2


        # Put in Order for images of year 2023
        python planetdownloader order \
            --geojson $file \
            --itemtype PSScene \
            --bundle analytic_sr_udm2 \
            --start 2023-01-01 \
            --end 2023-12-31 \
            --maxclouds 0.2 \
            --clip

    fi
done


#================================================================================
# Save order list to file
# planet orders list --limit 550  | jq -rs '.[] | "\(.id) \(.created_on) \(.state) \(.name)"'

planet orders list  --limit 530 --state success --pretty | jq -r .id > order_list.txt


#================================================================================
#  Loop through lines of order ids 

# Empty directory
rm -r ../../output/results/planet/satus/indiv
mkdir ../../output/results/planet/satus/indiv


for orderid in $(cat order_list.txt | tr -d '[]"' | tr , '\n'); do
    printf '%s\n' "$orderid"

    # planet orders wait $orderid
    planet orders download $orderid --directory ../../output/results/planet/satus/indiv

done < order_list.txt




# do echo $i; 
# Use Planet CLI to activate and download images
# orderid=$(planet orders list --limit 1 | jq -r .id)

# python planetdownloader download \
# --start 2022-01-01 \
# --end 2023-12-31 \
# --orderstate success \
# --outdir ../../output/results/planet/satus/indiv


# # The 
# # There is this commented in the planet downloader:  if AOI_POLY.is_file():
# python planetdownloader order \
#     --geojson ../../output/results/satus/riv/indiv/indiv_riv_ww_0.geojson \
#     --itemtype PSScene \
#     --bundle analytic_sr_udm2 \
#     --start 2022-01-01 \
#     --end 2022-03-01 \
#     --maxclouds 0.5 \
#     --directory ../output/results/planet/satus/indiv

# --bandmath ndvi evi2 --





#================================================================================

# planet data filter  \
#  --date-range acquired gte 2021-01-01 \
#  --date-range acquired lte 2023-12-31 \
#  --asset ortho_analytic_4b_sr \
#  --range cloud_percent lt 10 \
#  --geom satus_riv_bbox.geojson > satus_riv_bbox_planet_filter.json | \
#  planet data stats PSScene --interval year --filter -

# planet data stats --limit 10 --pretty PSScene --filter satus_riv_bbox_planet_filter.json > satus_riv_bbox_planet_stats.json
# planet data filter --permission --std-quality | planet data search --pretty PSScene --filter -
 # planet data stats PSScene --filter filter.json --interval year --filter -
 # planet data search --limit 0 PSScene --filter - > ../output/results/satus/satus_bbox_planet_search.json

# planet data search --limit 30 PSScene
# planet data filter --geom rivers_simplified_satus_bufsimp_bbox.geojson | planet data search --limit 500 PSScene --filter -
# ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json > s32_filter.json
 # --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json > s32_filter.json
#================================================================================
# Combine filter and search together 
# planet data filter  \
#  --date-range acquired gte 2023-01-01 \
#  --date-range acquired lte 2023-10-31 \
#  --asset ortho_analytic_4b_sr \
#  --range cloud_percent lt 10 \
#  --geom ./satus_clip_aoi/NHD_satus_flowlines_buffer_9m_simpl_S32_reproj.json > s32_filter.json | \
#  planet data search --limit 0 PSScene --filter - > s32_search_output4.json


# planet data filter  \
#  --date-range acquired gte 2021-01-01 \
#  --date-range acquired lte 2023-12-31 \
#  --asset ortho_analytic_4b_sr \
#  --range cloud_percent lt 10 \
#  --geom satus_riv_bbox.geojson > satus_riv_bbox_planet_filter.json | \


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
