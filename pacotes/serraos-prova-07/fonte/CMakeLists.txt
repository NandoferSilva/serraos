cmake_minimum_required(VERSION 3.20)
project(serraos-controle VERSION 0.3.1 LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)

find_package(Qt6 REQUIRED COMPONENTS Core Gui Quick Qml DBus)
find_package(KF6 REQUIRED COMPONENTS Config NetworkManagerQt BluezQt)
find_package(KF6PulseAudioQt REQUIRED)
find_package(LayerShellQt REQUIRED)
find_package(LibTaskManager REQUIRED)

ecm_add_qml_module(serraoscontrole URI "org.serraos.controle" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraoscontrole PRIVATE estados.cpp estados.h janela.cpp janela.h aplicativos.cpp aplicativos.h)
ecm_target_qml_sources(serraoscontrole SOURCES
    qml/Painel.qml
    qml/Material.qml
    qml/Cores.qml
    qml/Glifo7.qml
    qml/Cartao.qml
    qml/Acionavel.qml
    qml/Bloco.qml
    qml/Chave.qml
    qml/Regua.qml
    qml/Linha.qml
    qml/Nota.qml
    qml/Dica.qml
    qml/Saida.qml
    qml/AvisoSaida.qml
    qml/BotaoIcone.qml
    qml/NaoPerturbe.qml
    qml/desenhos.js)
target_link_libraries(serraoscontrole PRIVATE Qt6::Quick Qt6::Qml Qt6::DBus KF6::ConfigCore
    KF6::NetworkManagerQt KF6::BluezQt KF6::PulseAudioQt LayerShellQt::Interface PW::LibTaskManager)
ecm_finalize_qml_module(serraoscontrole DESTINATION ${KDE_INSTALL_QMLDIR})
