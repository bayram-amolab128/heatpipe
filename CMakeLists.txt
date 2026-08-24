cmake_minimum_required(VERSION 3.16 FATAL_ERROR)

project(HeatPipe LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(MINGW)
    add_compile_options(-fpermissive)
endif()


# ============================================================
# ASL paths
# ============================================================

set(ASL_ROOT
    "${CMAKE_SOURCE_DIR}/ASL-0.1.7"
)

set(ASL_BUILD
    "${ASL_ROOT}/build-asl-static"
)


# ============================================================
# Dependencies needed by ASL
# ============================================================

find_package(OpenCL 1.1 REQUIRED)

find_package(
    Boost 1.53 REQUIRED
    COMPONENTS
        program_options
        filesystem
        system
)


# Same VTK search logic used by ASL 0.1.7
find_package(
    VTK 6.1 QUIET
    COMPONENTS
        vtkRenderingCore
        vtkImagingCore
        vtkFiltersCore
        vtkFiltersHybrid
        vtkIOCore
        vtkIOGeometry
        vtkIOLegacy
        vtkIOXML
        vtkIOMINC
        vtkCommonCore
        vtkViewsCore
        vtkftgl
        vtksys
        vtkDICOMParser
        vtkexpat
        vtkzlib
    NO_MODULE
)

if(NOT VTK_FOUND)

    find_package(
        VTK 7.0 REQUIRED
        COMPONENTS
            vtkRenderingCore
            vtkImagingCore
            vtkFiltersCore
            vtkFiltersHybrid
            vtkIOCore
            vtkIOGeometry
            vtkIOLegacy
            vtkIOXML
            vtkIOMINC
            vtkCommonCore
            vtkViewsCore
            vtksys
            vtkDICOMParser
            vtkexpat
            vtkzlib
        NO_MODULE
    )

endif()

include(${VTK_USE_FILE})


# ============================================================
# Include paths needed by ASL
# ============================================================

include_directories(
    SYSTEM

    ${OpenCL_INCLUDE_DIRS}
    ${Boost_INCLUDE_DIRS}

    "${ASL_ROOT}/src"
    "${ASL_ROOT}/src/acl"
    "${ASL_ROOT}/src/num"
    "${ASL_ROOT}/src/numExtend"
)


# ============================================================
# Build my heat-pipe program
# ============================================================

add_subdirectory(src)