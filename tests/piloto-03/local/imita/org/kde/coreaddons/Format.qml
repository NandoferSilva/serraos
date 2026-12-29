pragma Singleton
import QtQuick
QtObject { function formatByteSize(b) { return (b / 1048576).toFixed(1).replace(".", ",") + " MiB" } function formatRelativeDate(t) { return "Ontem" } }
