import QtQuick
ListModel {
    id: m
    enum J { JobStateStopped, JobStateRunning, JobStateSuspended }
    enum G { GroupDisabled }
    enum U { LowUrgency = 1, NormalUrgency = 2, CriticalUrgency = 4 }
    property bool showNotifications; property bool showJobs; property bool showExpired; property bool showDismissed; property bool showAddedDuringInhibition
    property int groupMode; property int urgencies
    Component.onCompleted: { Banco.lista = m; for (const t of Banco.guardadas) append(t) }
}
