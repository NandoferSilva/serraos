pragma Singleton
import QtQuick
QtObject { enum B { Dark, Light }
 function brightnessForColor(c) { return (0.299*c.r+0.587*c.g+0.114*c.b) > 0.5 ? ColorUtils.Light : ColorUtils.Dark } }
