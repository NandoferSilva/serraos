cmake_minimum_required(VERSION 3.20)
project(serraos-miniaturas VERSION 0.7.3 LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)

find_package(Qt6 REQUIRED COMPONENTS Core DBus Gui Quick Qml)
find_package(KF6 REQUIRED COMPONENTS Config WindowSystem)

ecm_add_qml_module(serraosminiaturas URI "org.serraos.miniaturas" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraosminiaturas PRIVATE moldura.cpp moldura.h realce.cpp realce.h espera.cpp espera.h)
ecm_target_qml_sources(serraosminiaturas SOURCES
    qml/Miniaturas.qml
    qml/Seletor.qml
    qml/Miniatura.qml
    qml/Imagem.qml
    qml/Midia.qml
    qml/Comandos.qml
    qml/Volume.qml)
target_link_libraries(serraosminiaturas PRIVATE Qt6::DBus Qt6::Quick Qt6::Qml KF6::ConfigCore KF6::WindowSystem)
ecm_finalize_qml_module(serraosminiaturas DESTINATION ${KDE_INSTALL_QMLDIR})
