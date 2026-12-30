# FogPad as a WCLAP, see docs/vst3.md in circuit-forge
cmake_minimum_required(VERSION 3.25)
project(fogpad VERSION 1.0.3 LANGUAGES C CXX ASM)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
set(CIRCUIT_FORGE "${CMAKE_CURRENT_LIST_DIR}/../../circuit-forge" CACHE PATH "circuit-forge checkout")
include("${CIRCUIT_FORGE}/cmake/circuit-forge-vst3.cmake")

set(ROOT "${CMAKE_CURRENT_LIST_DIR}/..")
set(BUNDLE "${CMAKE_BINARY_DIR}/fogpad.wclap")
file(GLOB sources "${ROOT}/src/*.cpp" "${ROOT}/src/ui/*.cpp")
list(REMOVE_ITEM sources "${ROOT}/src/vstentry_vst2.cpp")
add_executable(fogpad ${sources})
target_compile_definitions(fogpad PRIVATE PLUGIN_COPYRIGHT=igorski.nl PLUGIN_MAJOR_VERSION=1 PLUGIN_MINOR_VERSION=0
    PLUGIN_RELEASE_NUMBER=3 PLUGIN_BUILD_NUMBER=1)
if(EMSCRIPTEN)
    circuit_forge_vst3_editor(fogpad BUNDLE "${BUNDLE}"
        RESOURCES "${ROOT}/resource/plugin.uidesc" "${ROOT}/resource/background.png" "${ROOT}/resource/version.png")
else()
    circuit_forge_vst3_module(fogpad BUNDLE "${BUNDLE}" ID nl.igorski.fogpad SIZE 930 530
        DESCRIPTION "Reverb whose reflections can be frozen, filtered, pitch shifted and disintegrated" FEATURES reverb stereo)
endif()
