# usage: waterdetect [-h] [-GC] [-i INPUT] [-o OUT] [-s SHP] [-p PRODUCT]
#                    [-c CONFIG]
# 
# The waterdetect is a high speed water detection algorithm for satellite
# images. It will loop through all images available in the input folder and
# write results for every combination specified in the .ini file to the output
# folder. It can also run for single images from Python console or Jupyter
# notebook. Refer to the onlinedocumentation
# 
# optional arguments:
#   -h, --help            show this help message and exit
#   -GC, --GetConfig      Copy the WaterDetect.ini from the package into the
#                         specifieddirectory and skips the processing. Once
#                         copied you can edit the .ini file and launch the
#                         waterdetect without -c option.
#   -i INPUT, --input INPUT
#                         The products input folder. Required.
#   -o OUT, --out OUT     Output directory. Required.
#   -s SHP, --shp SHP     SHP file. Optional.
#   -p PRODUCT, --product PRODUCT
#                         The product to be processed (S2_THEIA, L8_USGS, S2_L1C
#                         or S2_S2COR)
#   -c CONFIG, --config CONFIG
#                         Configuration .ini file. If not specified
#                         WaterDetect.ini from current dir and used as default
# 
# To copy the package's default .ini file into the current directory, type:
# `waterdetect -GC .` without other arguments and it will copy WaterDetect.ini
# into the current directory.

waterdetect -i ~/Documents/projects/planet/planet_imgs/20210505_152738_0f3c_3B_udm2.tif  -o ./wd_output_test.tif

waterdetect -i ../../output/results/planet/satus/indiv/ffdbc24c-28e0-4096-95ae-5e14b48ec70b/PSScene/20230215_183447_20_2477_3B_AnalyticMS_SR_clip.tif \
 -o test.tif

waterdetect \
	-i /Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/scripts/WaterDetect/20230215_183447_20_2477_3B_AnalyticMS_SR_clip.tif \
	-o test.tif \
	--single



waterdetect \
	-i /Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/outputresults/planet/satus/indiv/ffdbc24c-28e0-4096-95ae-5e14b48ec70b/PSScene \
	-o test.tif \
	--single



# waterdetect -i c:/input_folder -o -c:/output_folder -p S2_THEIA