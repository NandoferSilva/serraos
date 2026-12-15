cmake_minimum_required(VERSION 3.20)
project(serraos-clima VERSION 0.1.0 LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
include(KDEInstallDirs)
include(KDECMakeSettings)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

find_package(Qt6 REQUIRED COMPONENTS Core)
find_package(KF6 REQUIRED COMPONENTS CoreAddons KIO UnitConversion)
find_package(PlasmaWeather 6.8 REQUIRED)

kcoreaddons_add_plugin(serraos_openmeteo INSTALL_NAMESPACE "plasma/weather_ions")
target_sources(serraos_openmeteo PRIVATE ion_open_meteo.cpp ion_open_meteo.h)
target_link_libraries(serraos_openmeteo PRIVATE Plasma::Weather::Ion KF6::KIOCore KF6::CoreAddons KF6::UnitConversion)
