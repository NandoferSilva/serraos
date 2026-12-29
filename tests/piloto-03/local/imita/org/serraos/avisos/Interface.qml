import QtQuick
QtObject {
        id: mi
        property int index; property int notificationType: 1; property bool inGroup: false; property bool inHistory: false
        property var applicationIconSource: "app"; property string applicationName: "Firefox"; property string originName; property string summary: "Mãe"; property var time: new Date()
        property bool configurable: true; property bool dismissable: false; property bool dismissed: false; property bool closable: true
        property string body: "Mensagem de voz (1:15)"; property string accessibleDescription; property var icon; property list<url> urls: []; property int urgency: 2
        property int jobState; property int percentage; property int jobError: 0; property bool suspendable; property bool killable; property QtObject jobDetails
        property string configureActionLabel; property list<string> actionNames: []; property list<string> actionLabels: []; property bool hasDefaultAction: false; property bool addDefaultAction: false; property string defaultActionLabel: "Ver"
        property bool hasReplyAction: false; property string replyActionLabel; property string replyPlaceholderText; property string replySubmitButtonText; property string replySubmitButtonIconName; property bool replying: false; property bool hasPendingReply: false
        property real timeout: 7000; property real remainingTime: 4000
        signal bodyClicked; signal closeClicked; signal configureClicked; signal dismissClicked; signal actionInvoked(string actionName); signal defaultActionInvoked; signal replied(string text); signal openUrl(string url); signal fileActionInvoked(QtObject action); signal forceActiveFocusRequested; signal suspendJobClicked; signal resumeJobClicked; signal killJobClicked
        function nota(x) { Registro.chamadas.push(summary + ":" + x) }
        onCloseClicked: nota("fechar"); onConfigureClicked: nota("ajustes"); onDismissClicked: nota("recolher"); onActionInvoked: (a) => nota("acao " + a); onDefaultActionInvoked: nota("padrao"); onReplied: (t) => nota("resposta " + t); onOpenUrl: (u) => nota("abrir " + u); onForceActiveFocusRequested: nota("foco"); onSuspendJobClicked: nota("pausar"); onResumeJobClicked: nota("retomar"); onKillJobClicked: nota("cancelar")
    }
