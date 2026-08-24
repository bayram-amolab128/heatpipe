include_directories(${CMAKE_SOURCE_DIR}/src)

add_executable(heatpipe-general heatpipe.cc)
#add_executable(heatpipe SMmulticomp_test.cc)

target_link_libraries(
    heatpipe-general
    aslnum
    aslvtk
    asl
)