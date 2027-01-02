cmake_minimum_required(VERSION 3.20)
project(serraos-topo VERSION 0.6.1 LANGUAGES C CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)

find_package(Qt6 REQUIRED COMPONENTS Core Gui Quick Qml DBus Network WaylandClient)
find_package(PkgConfig REQUIRED)
pkg_get_variable(PROTOCOLOS_WAYLAND wayland-protocols pkgdatadir)
pkg_check_modules(WAYLAND_CLIENT REQUIRED IMPORTED_TARGET wayland-client)
find_package(KF6 REQUIRED COMPONENTS CoreAddons Config WindowSystem KirigamiPlatform)
find_package(PlasmaWeather 6.8 REQUIRED)
find_package(Plasma 6.8 REQUIRED)

ecm_add_qml_module(serraostopo URI "org.serraos.topo" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraostopo PRIVATE
    paisagem.cpp paisagem.h
    clima.cpp clima.h
    cidade.cpp cidade.h
    area.cpp area.h
    ajustes.cpp ajustes.h
    vidro.cpp vidro.h)
qt6_generate_wayland_protocol_client_sources(serraostopo PRIVATE_CODE FILES
    ${PROTOCOLOS_WAYLAND}/staging/ext-background-effect/ext-background-effect-v1.xml)
ecm_target_qml_sources(serraostopo SOURCES
    qml/TextoTopo.qml
    qml/Glifo.qml
    qml/Regiao.qml
    qml/FundoDoPainel.qml
    qml/Foco.qml
    qml/SimboloTopo.qml
    qml/MaterialDock.qml
    qml/simbolos.js)
target_link_libraries(serraostopo PRIVATE
    Qt6::Quick Qt6::Qml Qt6::DBus Qt6::Network Qt6::WaylandClient PkgConfig::WAYLAND_CLIENT
    KF6::ConfigCore KF6::ConfigQml KF6::CoreAddons KF6::WindowSystem KF6::KirigamiPlatform
    Plasma::Plasma Plasma::Weather::Data Plasma::Weather::Ion)
ecm_finalize_qml_module(serraostopo DESTINATION ${KDE_INSTALL_QMLDIR})
