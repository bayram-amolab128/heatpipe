# ============================================================
# Heat-pipe executable
# ============================================================

add_executable(
    heatpipe-v0.1
    heatpipe.cc
)

# ============================================================
# Heat-pipe executable location
# ============================================================
set_target_properties(
    heatpipe-v0.1
    PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}"
)

# ============================================================
# My source headers
# ============================================================

target_include_directories(
    heatpipe-v0.1

    PRIVATE

        "${CMAKE_CURRENT_SOURCE_DIR}"
)


# ============================================================
# ASL static libraries
# ============================================================

set(ASL_LIBS

    "${ASL_BUILD}/src/numExtend/libaslnumext.a"

    "${ASL_BUILD}/src/num/libaslnum.a"

    "${ASL_BUILD}/src/libaslvtk.a"

    "${ASL_BUILD}/src/libasl.a"

    "${ASL_BUILD}/src/libaslcommon.a"

    "${ASL_BUILD}/src/acl/libaslacl.a"
)


# ============================================================
# Link
# ============================================================

target_link_libraries(
    heatpipe-v0.1

    PRIVATE

        "-Wl,--start-group"

        ${ASL_LIBS}

        "-Wl,--end-group"

        ${OpenCL_LIBRARIES}

        ${Boost_LIBRARIES}

        ${VTK_LIBRARIES}
)