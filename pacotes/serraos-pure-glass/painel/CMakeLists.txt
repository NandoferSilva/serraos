cmake_minimum_required(VERSION 3.20)
project(serraos-painel VERSION 0.7.2 LANGUAGES CXX)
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
find_package(Plasma 6.8 REQUIRED)

# comum aos painéis do topo: a janela, o material e as cores
ecm_add_qml_module(serraospainel URI "org.serraos.painel" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraospainel PRIVATE janela.cpp janela.h destaque.h)
ecm_target_qml_sources(serraospainel SOURCES
    qml/Material.qml
    qml/Cores.qml
    qml/derivar.js)
target_link_libraries(serraospainel PRIVATE Qt6::Quick Qt6::Qml LayerShellQt::Interface Plasma::Plasma)
ecm_finalize_qml_module(serraospainel DESTINATION ${KDE_INSTALL_QMLDIR})

# o conteúdo do calendário, só em QML; não depende da Central de Controle
ecm_add_qml_module(serraoscalendario URI "org.serraos.calendario" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
ecm_target_qml_sources(serraoscalendario SOURCES
    ../calendario/Calendario.qml
    ../calendario/CasaCalendario.qml
    ../calendario/BotaoCalendario.qml)
target_link_libraries(serraoscalendario PRIVATE Qt6::Qml)
ecm_finalize_qml_module(serraoscalendario DESTINATION ${KDE_INSTALL_QMLDIR})
