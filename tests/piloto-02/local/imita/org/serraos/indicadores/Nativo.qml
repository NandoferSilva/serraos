pragma Singleton
import QtQuick
QtObject { property bool semServico: false; property var pedidos: []; property var j: null
 function servico() { return semServico ? null : pyO } function janela() { return j }
 function vestir(w, r, v) { for (const f of w.contentItem.children) if (f.objectName === "nativo") { f.opacity = 0; pedidos.push([r, v]); return true } return false }
 function despir() { for (const f of j.contentItem.children) if (f.objectName === "nativo") f.opacity = 1 } }
