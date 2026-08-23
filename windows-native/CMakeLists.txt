cmake_minimum_required(VERSION 3.21)
project(Republic2030Windows LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_executable(republic2030_windows
    src/main.cpp
    src/game_content.cpp
)
target_include_directories(republic2030_windows PRIVATE include)

if (WIN32)
    target_compile_definitions(republic2030_windows PRIVATE UNICODE _UNICODE NOMINMAX)
endif()

include(GNUInstallDirs)
install(TARGETS republic2030_windows RUNTIME DESTINATION .)
install(DIRECTORY assets/content350 DESTINATION assets)

if (CMAKE_SYSTEM_PROCESSOR MATCHES "^(ARM64|aarch64|arm64)$")
    set(REPUBLIC2030_ARCH "arm64")
elseif (CMAKE_SIZEOF_VOID_P EQUAL 8)
    set(REPUBLIC2030_ARCH "x64")
else()
    set(REPUBLIC2030_ARCH "x86")
endif()
set_target_properties(republic2030_windows PROPERTIES OUTPUT_NAME "republic2030-${REPUBLIC2030_ARCH}")
