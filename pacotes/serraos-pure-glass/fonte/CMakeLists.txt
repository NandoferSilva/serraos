cmake_minimum_required(VERSION 3.20)
project(serraos-central VERSION 0.5.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(Qt6 6.9 REQUIRED COMPONENTS Core Gui Widgets Qml Quick QuickControls2 DBus)
find_package(KF6Config REQUIRED)
find_package(KF6Service REQUIRED)
find_package(KF6KIO REQUIRED)
find_package(KF6WindowSystem REQUIRED)
find_package(LayerShellQt REQUIRED)
qt_standard_project_setup(REQUIRES 6.5)

qt_add_executable(serraos-central main.cpp central.cpp central.h apps.cpp apps.h)
qt_add_qml_module(serraos-central
    URI SerraOS.Central
    VERSION 1.0
    QML_FILES qml/Main.qml qml/Icone.qml qml/Tokens.qml qml/Apoio.qml
)
target_link_libraries(serraos-central PRIVATE
    Qt6::Widgets Qt6::Qml Qt6::Quick Qt6::QuickControls2 Qt6::DBus
    KF6::ConfigCore KF6::Service KF6::KIOGui KF6::WindowSystem LayerShellQt::Interface)

install(TARGETS serraos-central RUNTIME DESTINATION bin)
install(FILES org.serraos.central.desktop DESTINATION share/applications)
install(FILES org.serraos.Central.service DESTINATION share/dbus-1/services)
