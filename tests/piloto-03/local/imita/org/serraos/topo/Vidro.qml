pragma Singleton
import QtQuick
QtObject { property bool desfoque: true; property string nivel: "medium"; signal mudou(); onNivelChanged: mudou(); onDesfoqueChanged: mudou() }
