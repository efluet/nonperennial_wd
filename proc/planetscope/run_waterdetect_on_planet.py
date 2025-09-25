
#%% Run WaterDetect on Sentinel-2 image
# The difference between L1C and L2A images is that L2A has been atmospherically corrected. 
# Therefore, L2A is Bottom of Atmosphere values and L1C is Top of Atmosphere values.

# - NOTE:  
# Got S2_L1C working with WaterDetect for Nir2 only, but not S2_L2A.
# Also needed to change seaborn
# The PDB breakpoints were not working in the WaterDetect code.
# There are two different WaterDetect installations; one in lib;  Figure out which one is being used.
#  THERE IS A 3RD WATERDETECT INSTALLATION IN THE ANACONDAS ENVIRONMENT: /Users/flue473/opt/anaconda3/envs/rcsfa/lib/python3.9/site-packages/waterdetect
#  -->  Modify seaborn style whitegrid to v0_8
#  -->  Fix: AttributeError: 'NoneType' object has no attribute 'water_mask'
#  -->  Q: COULD THE 

# import ipdb
# import inspect
# members = inspect.getmembers(wd.DWWaterDetect, predicate=inspect.isfunction)

# Import waterdect
import waterdetect as wd

# Reload the waterdetect module to ensure any changes are applied
import importlib
importlib.reload(wd)






#%%----------------------------------------------------------------------------------
# Run WD on planetscope mimicking S2_PLANETARY

# Reimport
import waterdetect as wd


planet_img_dir = '/Users/flue473/big_data/planetscope/scenes/planet/S2PC_test/'

wd.DWWaterDetect.run_water_detect(
    input_folder = planet_img_dir,
    output_folder = '.',
    single_mode = True,
    config_file = 'WaterDetect/WaterDetect.ini',
    product = 'S2_PLANETARY' ) 






#%%----------------------------------------------------------------------------------
# Test WD on S2 S2_L1C image
# !!!  THIS ONE WORKS

if 0:


    # # Test input from S2 L1C
    s2_img_dir = 'WaterDetect/test_s2/S2A_MSIL1C_20230327T184001_N0509_R070_T11TLL_20230327T222248.SAFE'

    wd.DWWaterDetect.run_water_detect(
        input_folder = s2_img_dir,
        output_folder = '.',
        single_mode = True,
        config_file = 'WaterDetect/WaterDetect.ini',
        product = 'S2_L1C' )  # S2_L1C


#%%----------------------------------------------------------------------------------
# Run WD on planetscope mimicking S2_L1C

# TODO: Figure out why NDVI doesnt work in WD.

# Reimport
import waterdetect as wd

# Get reformatted planetscope images
planet_img_dir = '/Users/flue473/big_data/planetscope/scenes/planet/S2AL1C_template'

wd.DWWaterDetect.run_water_detect(
    input_folder = planet_img_dir,
    output_folder = '.',
    single_mode = True,
    config_file = 'WaterDetect/WaterDetect.ini',
    product = 'S2_L1C' )  



#%%----------------------------------------------------------------------------------
# Test WD on S2 PLANETARY image
# NOT WORKING
if 0:


    # S2 test input for S2_PLANETARY
    s2_img_dir = '/Users/flue473/Library/CloudStorage/OneDrive-PNNL/Documents/projects/rcsfa/st2b_satus/data/s2/s2_planetarycomp_ex'

    wd.DWWaterDetect.run_water_detect(
        input_folder = s2_img_dir,
        output_folder = '.',
        single_mode = True,
        config_file = 'WaterDetect/WaterDetect.ini',
        product = 'S2_PLANETARY' )





# to debug with pdb:
# python -m pdb planetscope/run_waterdetect_on_planet.py 
