# HeatPipe Simulation
This repository is a research support project. We develop a thermodynamic simulation that investigates the heat-pipe mode in a hot NaK, Li/Li2 spectroscopy experiment. 

# ASL -0.1.7
The ASL source is currently prebuilt as static libraries (.a) and linked statically to 
the heatpipe soruces in the CMakeLists.txt.

# Boost
Need to install boost under mingw msys system and other tools (to describe later)

# Build
    rm -rf build (if old build exists)
    cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
    cmake --build build -j


# How to run the executable
1. Create bound stl for the heatpipe (e.g: heatpipe-NaK.stl)
2. Create parameters .txt for the heatpipe (e.g: heatpipe-NaK.txt)
3. Run the executable like this:

        cd build
        ./heatpipe-v0.1.exe ../inputs/heatpipe-NaK.stl ../inputs/heatpipe-NaK.txt

    The .vti outputs are generated in results folder, use paraview to visualize the outputs.





