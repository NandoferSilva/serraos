cmake_minimum_required(VERSION 3.20)
project(serraos-vpn VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(Qt6 6.6 REQUIRED COMPONENTS Core Gui Widgets Qml Quick QuickControls2 DBus)
find_package(KF6DBusAddons REQUIRED)
# módulo QML em qrc:/qt/qml (onde o loadFromModule procura)
qt_standard_project_setup(REQUIRES 6.5)

qt_add_executable(serraos-vpn main.cpp conector.cpp conector.h)
qt_add_qml_module(serraos-vpn
    URI SerraOS.Vpn
    VERSION 1.0
    QML_FILES qml/Main.qml
)
qt_add_resources(serraos-vpn "icones"
    PREFIX "/"
    FILES icones/bandeja-conectado.svg icones/bandeja-desconectado.svg
          icones/bandeja-aguardando.svg icones/bandeja-erro.svg
)
target_link_libraries(serraos-vpn PRIVATE
    Qt6::Widgets Qt6::Qml Qt6::Quick Qt6::QuickControls2 Qt6::DBus KF6::DBusAddons)

install(TARGETS serraos-vpn RUNTIME DESTINATION bin)
install(FILES org.serraos.vpn.desktop DESTINATION share/applications)
install(FILES org.serraos.vpn.svg DESTINATION share/icons/hicolor/scalable/apps)
