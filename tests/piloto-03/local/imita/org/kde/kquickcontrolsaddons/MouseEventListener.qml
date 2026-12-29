import QtQuick
Item { id: r; signal clicked()
 Item { anchors.fill: parent; z: 1; PointHandler { property point p; onActiveChanged: if (active) p = point.position; else if (Math.abs(point.position.x - p.x) + Math.abs(point.position.y - p.y) < 10) r.clicked() } } }
