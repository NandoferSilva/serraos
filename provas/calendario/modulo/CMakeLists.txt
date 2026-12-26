cmake_minimum_required(VERSION 3.20)
project(serraos-calendario VERSION 0.1.0 LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)

find_package(Qt6 REQUIRED COMPONENTS Core Gui Quick Qml)
find_package(LayerShellQt REQUIRED)

ecm_add_qml_module(serraoscalendario URI "org.serraos.calendario" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraoscalendario PRIVATE janela.cpp janela.h diario.h)
ecm_target_qml_sources(serraoscalendario SOURCES
    qml/Calendario.qml
    qml/CasaCalendario.qml
    qml/BotaoCalendario.qml
    qml/MaterialCalendario.qml)
target_link_libraries(serraoscalendario PRIVATE Qt6::Quick Qt6::Qml LayerShellQt::Interface)
ecm_finalize_qml_module(serraoscalendario DESTINATION ${KDE_INSTALL_QMLDIR})
