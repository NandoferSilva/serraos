# SerraOS — org.serraos.indicadores, do Piloto 02: os indicadores temporários (volume, brilho, microfone e demais mensagens) na janela nativa do Plasma.
cmake_minimum_required(VERSION 3.20)
project(serraos-indicadores LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_AUTOMOC ON)
find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)
find_package(Qt6 REQUIRED COMPONENTS Core Gui DBus Quick Qml)
find_package(KF6 REQUIRED COMPONENTS Config WindowSystem)
ecm_add_qml_module(serraosindicadores URI "org.serraos.indicadores" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraosindicadores PRIVATE nativo.cpp nativo.h)
ecm_target_qml_sources(serraosindicadores SOURCES
    qml/Ligacao.qml
    qml/Leitura.qml
    qml/Aparelhos.qml
    qml/Indicador.qml
    qml/Fundo.qml
    qml/Simbolo.qml
    qml/desenhos.js)
target_link_libraries(serraosindicadores PRIVATE Qt6::DBus Qt6::Quick Qt6::Qml KF6::ConfigCore KF6::WindowSystem)
ecm_finalize_qml_module(serraosindicadores DESTINATION ${KDE_INSTALL_QMLDIR})
