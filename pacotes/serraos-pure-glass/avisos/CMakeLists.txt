# SerraOS — org.serraos.avisos, do Piloto 03: os avisos flutuantes e o histórico, dentro das janelas e dos modelos do Plasma.
cmake_minimum_required(VERSION 3.20)
project(serraos-avisos LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_AUTOMOC ON)
find_package(ECM REQUIRED NO_MODULE)
list(APPEND CMAKE_MODULE_PATH ${ECM_MODULE_PATH})
set(QT_MAJOR_VERSION 6)
include(KDEInstallDirs)
include(KDECMakeSettings)
include(ECMQmlModule)
find_package(Qt6 REQUIRED COMPONENTS Core Gui Quick Qml)
find_package(KF6 REQUIRED COMPONENTS Config WindowSystem)
ecm_add_qml_module(serraosavisos URI "org.serraos.avisos" VERSION 1.0 GENERATE_PLUGIN_SOURCE DEPENDENCIES QtQuick)
target_sources(serraosavisos PRIVATE vidraca.cpp vidraca.h escolha.cpp escolha.h)
ecm_target_qml_sources(serraosavisos SOURCES
    qml/Ligacao.qml
    qml/Vestido.qml
    qml/Historico.qml
    qml/Aviso.qml
    qml/Cabeca.qml
    qml/Arquivo.qml
    qml/Tarefa.qml
    qml/Grafico.qml
    qml/IconeDoArquivo.qml
    qml/Acoes.qml
    qml/Resposta.qml
    qml/BotaoTexto.qml
    qml/BotaoGlifo.qml
    qml/Glifo.qml
    qml/Recorte.qml
    qml/Fundo.qml
    qml/Tema.qml
    qml/desenhos.js)
target_link_libraries(serraosavisos PRIVATE Qt6::Quick Qt6::Qml KF6::ConfigCore KF6::WindowSystem)
ecm_finalize_qml_module(serraosavisos DESTINATION ${KDE_INSTALL_QMLDIR})
