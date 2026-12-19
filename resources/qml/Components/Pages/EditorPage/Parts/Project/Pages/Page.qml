import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Shapes

import "../../../../../Theme"
import "Parts"

Item {
    id: root

    clip: true

    property string pageTitle: qsTr("Untitled")
    property string pageMDate:  ""

    property var  project:    null
    property var  pageRef:    null
    property int  pageNumber: 1
    property int  pageTotal:  1
    property bool coverPage:  false

    property bool multipleSelection: false

    // ===== Rubber-band selection (root coordinates) =====
    property bool selectionActive: false
    property real selectionStartX: 0
    property real selectionStartY: 0
    property real selectionEndX:   0
    property real selectionEndY:   0



    // normalized rectangle -> works in every drag direction
    readonly property real selectionX: Math.min(selectionStartX, selectionEndX)
    readonly property real selectionY: Math.min(selectionStartY, selectionEndY)
    readonly property real selectionW: Math.abs(selectionEndX - selectionStartX)
    readonly property real selectionH: Math.abs(selectionEndY - selectionStartY)

    readonly property int workPageWidth:  project ? project.info.paperSize.width  : 4200
    readonly property int workPageHeight: project ? project.info.paperSize.height : 2970
    readonly property int snap:           10 // 1mm grid
    readonly property string mimeBlock:   "application/x-sti-block"
    readonly property string mimeSignal:  "application/x-sti-signal"

    readonly property bool placingBlock:  pendingPlacement.kind === "BlockInstance"
    readonly property bool placingSignal: pendingPlacement.kind === "SignalInstance"

    function snapped(value){
        return Math.round(value / snap) * snap
    }

    /* top-left corner of an item whose header is under the pointer, kept on the paper */
    function itemPosition(pointerPoint, itemWidth, itemHeight){
        return Qt.point(Math.max(0, Math.min(workPageWidth  - itemWidth,  snapped(pointerPoint.x - itemWidth / 2))),
                        Math.max(0, Math.min(workPageHeight - itemHeight, snapped(pointerPoint.y - 24))))
    }

    function selectItem(iUuid, propsIUuid){
        if(!root.project) return
        if(root.multipleSelection)
            root.project.addSelectedItem(iUuid)
        else{
            root.project.setSelectedItem(iUuid)
        }
        root.project.setPropertiesItem(propsIUuid)

        root.forceActiveFocus()
    }

    property var  selectedItemRefs: []

    function dragGroup(leader, dX, dY){
        if(selectedItemRefs.length === 0){
            const selectedIUuids = root.project.getSelectedItems()
            for(let j = 0; j < rep_Blocks.count; j++){
                const blockIt = rep_Blocks.itemAt(j)
                if(selectedIUuids.some(object => object === blockIt.ref.iUuid)){
                    selectedItemRefs.push(blockIt);
                }
            }
            for(let k = 0; k < rep_Signals.count; k++){
                const signalIt = rep_Signals.itemAt(k)
                if(selectedIUuids.some(object => object === signalIt.ref.iUuid)){
                    selectedItemRefs.push(signalIt);
                }
            }
        }

        const refs = selectedItemRefs
        for(let i = 0; i < refs.length; i++){
            const member = refs[i]
            if(member !== leader){
                member.move(dX, dY)
            }
        }
    }

    function releaseGroup(){
        const refs = selectedItemRefs

        for(let i = 0; i < refs.length; i++){
            const member = refs[i]
            root.project.cmdMoveItem(member.ref.iUuid, member.x, member.y);
        }
        selectedItemRefs = []
    }

    function rectIntersects(item, l, t, r, b){
        return item.x < r && item.x + item.width  > l &&
               item.y < b && item.y + item.height > t
    }

    function applySelection(){
        if(!root.project) return
        if(root.selectionW < 3 && root.selectionH < 3) return   // simple click, not a drag

        const tl = root.mapToItem(world, root.selectionX, root.selectionY)
        const br = root.mapToItem(world, root.selectionX + root.selectionW,
                                         root.selectionY + root.selectionH)
        const mSelectionPrev = root.multipleSelection
        root.multipleSelection = true
        for(let i = 0; i < rep_Blocks.count; ++i){
            const blockIt = rep_Blocks.itemAt(i)
            if(blockIt && blockIt.visible && blockIt.ref && rectIntersects(blockIt, tl.x, tl.y, br.x, br.y)){
                root.selectItem(blockIt.ref.iUuid, blockIt.ref.iUuid)
            }
        }
        for(let j = 0; j < rep_Signals.count; ++j){
            const signalIt = rep_Signals.itemAt(j)
            if(signalIt && signalIt.visible && signalIt.ref && rectIntersects(signalIt, tl.x, tl.y, br.x, br.y)){
                root.selectItem(signalIt.ref.iUuid, signalIt.ref.iUuidRef)
            }
        }
        root.multipleSelection = mSelectionPrev
    }

    function saveView(){
        if(!pageRef) return
        pageRef.viewX     = world.x
        pageRef.viewY     = world.y
        pageRef.viewScale = world.scale
        pageRef.viewValid = true
    }

    function movePlacement(pagePoint){
        pendingPlacement.pointer  = pagePoint
        pendingPlacement.overPage = pagePoint.x >= 0 && pagePoint.y >= 0 && pagePoint.x <= workPageWidth && pagePoint.y <= workPageHeight
    }

    function beginBlockPlacement(uuid){
        if(!project || coverPage)  return
        const blockGhost = root.pageRef.getBlockGhost(uuid)
        if(!blockGhost || !blockGhost.uuid) return
        pendingPlacement.kind      = blockGhost.tagName
        pendingPlacement.reference = blockGhost
        root.forceActiveFocus()
    }

    function beginSignalPlacement(uuid){
        if(!project || coverPage) return
        const signalGhost = root.pageRef.getSignalGhost(uuid)
        if(!signalGhost || !signalGhost.iUuid) return
        pendingPlacement.kind      = signalGhost.tagName
        pendingPlacement.reference = signalGhost
        root.forceActiveFocus()
    }

    function cancelPlacement(){
        pendingPlacement.kind      = ""
        pendingPlacement.reference = null
        pendingPlacement.fromDrag  = false
        pendingPlacement.overPage  = false
    }

    function commitPlacement(pagePoint){
        movePlacement(pagePoint)
        const reference = pendingPlacement.reference
        if(!reference || !pendingPlacement.overPage){
            cancelPlacement()
            return
        }
        if(root.placingBlock){
            const position = itemPosition(pagePoint, placementBlockGhost.width, placementBlockGhost.height)
            root.project.cmdPlaceBlock(reference.uuid, position.x, position.y)
        }else{
            const position = itemPosition(pagePoint, placementSignalGhost.width, placementBlockGhost.height)
            root.project.cmdPlaceSignal(reference.iUuidRef, position.x, position.y)
        }
        cancelPlacement()
        root.forceActiveFocus()
    }

    // ====== Keyboard Shortcuts ======
    Keys.onPressed: (event) => {
        if(event.key === Qt.Key_Escape){
            cancelPlacement()
            if(root.project){
                root.project.clearSelectedItems()
            }
            event.accepted = true
        }else if(event.key === Qt.Key_Delete || event.key === Qt.Key_Backspace){
            const SelectedItems = project.getSelectedItems();
            SelectedItems.forEach(function (item) {
                project.cmdRemove(item)
                event.accepted = true
            })
        }else if(event.key === Qt.ControlModifier || event.key === Qt.Key_Control){
            multipleSelection = true;
        }
    }

    Keys.onReleased: (event) => {
        if(event.key === Qt.ControlModifier || event.key === Qt.Key_Control){
            multipleSelection = false;
        }
    }

    // ====== Generic Placement Object ======
    QtObject{
        id: pendingPlacement
        property var    reference:  null
        property string kind:       ""

        property point  pointer:    Qt.point(0, 0)
        property bool   overPage:   false
        property bool   fromDrag:   false
        readonly property bool active: reference !== null
    }

    // ====== Background ======
    Rectangle {
        anchors.fill: parent
        color:        Theme.bgCanvas
    }

    // ===== Pan / wheel / deselect / rubber-band =====
    MouseArea {
        anchors.fill: parent

        acceptedButtons: Qt.LeftButton | Qt.MiddleButton | Qt.RightButton
        property real lastX: 0
        property real lastY: 0

        onPressed: (mouse) => {
            lastX = mouse.x
            lastY = mouse.y
            if(mouse.button === Qt.LeftButton){
                // Ctrl = add to current selection, otherwise start fresh
                if(root.project && !root.multipleSelection){
                    root.project.clearSelectedItems()
                }

                root.selectionStartX = mouse.x
                root.selectionStartY = mouse.y
                root.selectionEndX   = mouse.x
                root.selectionEndY   = mouse.y
                root.selectionActive = true
            }
            root.forceActiveFocus()
        }
        onReleased: (mouse) => {
            if(mouse.button === Qt.LeftButton && root.selectionActive){
                root.applySelection()
                root.selectionActive = false
            }
            root.saveView()
        }
        onPositionChanged: (mouse) => {
            // ===== Pan =====
            if(mouse.buttons & Qt.MiddleButton){
                world.x += mouse.x - lastX
                world.y += mouse.y - lastY
                lastX = mouse.x
                lastY = mouse.y
            }

            // ===== Rubber-band =====
            if(root.selectionActive && (mouse.buttons & Qt.LeftButton)){
                root.selectionEndX = mouse.x
                root.selectionEndY = mouse.y
            }
        }

        onWheel: (wheel) => {
            if((wheel.modifiers & Qt.MetaModifier && (Qt.platform.os === "osx" || Qt.platform.os === "macos")) || wheel.modifiers & Qt.ControlModifier){
                // ==== Zoom ====
                if(wheel.pixelDelta.y !== 0){
                    var scale_factor = wheel.angleDelta.y > 0 ? 1.12 : 1 / 1.12
                    var world_x = (wheel.x - world.x) / world.scale
                    var world_y = (wheel.y - world.y) / world.scale
                    var new_scale = Math.max(0.10, Math.min(20, world.scale * scale_factor))
                    world.scale = new_scale
                    world.x = wheel.x - world_x * new_scale
                    world.y = wheel.y - world_y * new_scale
                }
            }else{
                // ==== Pan ====
                world.x += wheel.pixelDelta.x
                world.y += wheel.pixelDelta.y / 2
            }
        }
    }

    Item {
        id: world
        width:  root.workPageWidth
        height: root.workPageHeight
        scale:  root.pageRef ? root.pageRef.viewScale : 0.2
        transformOrigin: Item.TopLeft

        // ====== Handler for track pad ====
        PinchHandler {
            target: world
            rotationAxis.enabled: false
        }

        // ====== Page shadow ======
        Rectangle {
            id: pageShadow
            x: 12
            y: 16
            width:  parent.width
            height: parent.height
            color: "black"; opacity: 0.35
        }
        // ====== Page background ======
        Rectangle {
            id: pageBackground
            anchors.fill: parent
            color: Theme.paper
        }
        // ===== Page frame ===========
        PageFrame {
            id: pageFrame
            anchors.fill: parent
            info:         root.project ? root.project.infoMap : ({})
            pageTitle:    root.pageTitle
            pageNumber:   root.pageNumber
            pageTotal:    root.pageTotal
            pageDate:     root.pageMDate
        }
        // ===== Cover Page Content =====
        Loader {
            active: root.coverPage
            x: 200
            y: 100
            width:  root.workPageWidth  - 300
            height: root.workPageHeight - 200
            sourceComponent: PageCover {
                info:       root.project ? root.project.info : ({})
                pageTotal:  root.pageTotal
                pageTitle:  qsTr("Cover")
                pageDate:   root.pageMDate
            }
        }
        // ================ Program on Page =================
        Repeater {
            id: rep_Blocks

            model: root.pageRef ? root.pageRef.blocks : ({})

            delegate: Block {
                id: blockItem
                worldScale: world.scale
                snap:       root.snap

                Connections {
                    target: root.project
                    /* deferred: never touch the TreeView layout from inside a model change / ongoing layout */
                    function onSelectedItemsChanged(){
                        selected = root.project.isSelectedItem(modelData.iUuid);
                    }
                }

                ref:   modelData
                selected: root.project.isSelectedItem(modelData.iUuid)
                onPressed: {
                    root.selectItem(modelData.iUuid, modelData.iUuid)
                }
                onDragged:  (dX, dY) => {
                    root.dragGroup(blockItem, dX, dY)
                }
                onReleased: (wx, wy) => {
                    root.releaseGroup()
                }

                onPortPressed:  (index, output) => { }
                onPortDragged:  (wx, wy) => { }
                onPortReleased: (wx, wy) => { }
            }
        }

        Repeater {
            id: rep_Signals

            model: root.pageRef ? root.pageRef.signalRefs : ({})

            delegate: Signal {
                id: signalItem

                worldScale: world.scale
                snap:       root.snap

                Connections {
                    target: root.project
                    /* deferred: never touch the TreeView layout from inside a model change / ongoing layout */
                    function onSelectedItemsChanged(){
                        selected = root.project.isSelectedItem(modelData.iUuid);
                    }
                }

                ref: modelData

                selected: root.project.isSelectedItem(modelData.iUuid)
                onPressed: {
                    root.selectItem(modelData.iUuid, modelData.iUuidRef)
                }

                onDragged:  (dX, dY) => {
                    root.dragGroup(signalItem, dX, dY)
                }
                onReleased: (wx, wy) => {
                    root.releaseGroup()
                }

                onPortPressed:  (index, output) => { }
                onPortDragged:  (wx, wy) => { }
                onPortReleased: (wx, wy) => { }
            }
        }

        Signal {
            id: placementSignalGhost

            ref:     root.placingSignal ?  pendingPlacement.reference : null
            visible: root.placingSignal && pendingPlacement.overPage
            ghost:   true

            z: 10
            x: root.itemPosition(pendingPlacement.pointer, width, height).x
            y: root.itemPosition(pendingPlacement.pointer, width, height).y
        }

        Block{
            id: placementBlockGhost

            ref:      root.placingBlock ?  pendingPlacement.reference : null
            visible:  root.placingBlock && pendingPlacement.overPage
            ghost:    true

            z: 10
            x: root.itemPosition(pendingPlacement.pointer, width, height).x
            y: root.itemPosition(pendingPlacement.pointer, width, height).y
        }
    }

    // ===== Rubber-band rectangle (dashed border) =====
    Shape {
        id: selectionRectangle
        visible: root.selectionActive && root.selectionW > 1 && root.selectionH > 1
        x:       root.selectionX
        y:       root.selectionY
        width:   root.selectionW
        height:  root.selectionH
        z:       100

        ShapePath {
            strokeColor: Theme.gray
            strokeWidth: 1
            strokeStyle: ShapePath.DashLine
            dashPattern: [ 4, 3 ]
            fillColor:   "transparent"

            startX: 0; startY: 0
            PathLine { x: selectionRectangle.width; y: 0 }
            PathLine { x: selectionRectangle.width; y: selectionRectangle.height }
            PathLine { x: 0;                        y: selectionRectangle.height }
            PathLine { x: 0;                        y: 0 }
        }
    }

    // ===== Placement of a block chosen in the menu: follows the pointer (mouse) or the finger (touch) =====
    MouseArea {
        anchors.fill: parent
        enabled:      pendingPlacement.active && !pendingPlacement.fromDrag
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton

        onPositionChanged: (mouse) => {
            root.movePlacement(mapToItem(world, mouse.x, mouse.y))
        }

        onReleased: (mouse) => {
            if(mouse.button === Qt.LeftButton)
                root.commitPlacement(mapToItem(world, mouse.x, mouse.y))
        }
        onExited: pendingPlacement.overPage = false
    }

    // ===== Placement by drag & drop: blocks from the top toolbar, signals from the tree =====
    DropArea {
        anchors.fill: parent
        enabled:      !root.coverPage
        keys:         [ root.mimeBlock, root.mimeSignal ]

        onEntered: (drag) => {
            if(drag.formats.indexOf(root.mimeBlock) >= 0)
                root.beginBlockPlacement(drag.getDataAsString(root.mimeBlock))
            else
                root.beginSignalPlacement(drag.getDataAsString(root.mimeSignal))

            if(!pendingPlacement.active){
                drag.accepted = false      // e.g. an Out signal that is already written
                return
            }
            pendingPlacement.fromDrag = true
            root.movePlacement(mapToItem(world, drag.x, drag.y))
        }
        onPositionChanged: (drag) => root.movePlacement(mapToItem(world, drag.x, drag.y))
        onExited:          root.cancelPlacement()
        onDropped: (drop) => {
            root.commitPlacement(mapToItem(world, drop.x, drop.y))
            drop.acceptProposedAction()
        }
    }
}