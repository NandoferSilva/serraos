cmake_minimum_required(VERSION 3.20)
project(serraos-aparencia VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(Qt6 6.9 REQUIRED COMPONENTS Core Gui Widgets Qml Quick QuickControls2 DBus)
find_package(KF6Config REQUIRED)
# módulo QML em qrc:/qt/qml (onde o loadFromModule procura)
qt_standard_project_setup(REQUIRES 6.5)

qt_add_executable(serraos-aparencia main.cpp aparencia.cpp aparencia.h)
qt_add_qml_module(serraos-aparencia
    URI SerraOS.Aparencia
    VERSION 1.0
    QML_FILES qml/Main.qml qml/CartaoTema.qml qml/MiniTela.qml qml/CartaoPapel.qml qml/AmostraVidro.qml
)
target_link_libraries(serraos-aparencia PRIVATE
    Qt6::Widgets Qt6::Qml Qt6::Quick Qt6::QuickControls2 Qt6::DBus KF6::ConfigCore)

install(TARGETS serraos-aparencia RUNTIME DESTINATION bin)
install(FILES org.serraos.aparencia.desktop DESTINATION share/applications)
install(FILES org.serraos.aparencia.svg DESTINATION share/icons/hicolor/scalable/apps)
