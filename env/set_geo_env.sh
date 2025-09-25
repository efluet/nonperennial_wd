

pip install -r requirements.txt
pip install geojsonio
pip install rasterio
pip install rioxarray


# https://environmental-modeling-workflows.github.io/watershed-workflow/build/html/install.html#local-installation

# Create the environment
conda create -n watershed_workflow -c conda-forge -c defaults python=3 numpy matplotlib scipy pandas geopandas ipython ipykernel jupyterlab nb_conda_kernels meshpy fiona rasterio shapely=1.8.4 cartopy pyepsg descartes pyproj requests sortedcontainers attrs pytest netcdf4 h5py tqdm libarchive

# Zhi Li doesnt use Docker to install.


cd Documents/projects/rcsfa/watershed-workflow
python -m pip install -e .



Check your python installation:

python -c 'import numpy, matplotlib, scipy, rasterio, fiona, shapely, cartopy, meshpy.triangle; print("SUCCESS")'