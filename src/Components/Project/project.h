#ifndef PROJECT_CLASS_H
#define PROJECT_CLASS_H

#include <QObject>
#include <QString>
#include <QVector>
#include <QHash>
#include <QSize>
#include <QUuid>
#include <QUndoStack>
#include <QVariantMap>
#include <QVariantList>

#include "../Document/xmlnode.h"
#include "../SchemaManager/schemamanager.h"

#include "Page/page.h"
#include "Tree/projecttree.h"

#define WORKSPACE_SCALE 10

/*
 * Project = one document (tree of XmlNode_class read from Project.xml).
 *
 *  - every entity has an IUuid (index m_hash_Index)
 *  - every change goes through 3 undo commands: InsertNode, RemoveNode, SetAttribute
 *    (see project_commands.h); the views (tree, pages, properties) listen to the
 *    signals below and update themselves
 *  - Save writes the tree back 1:1 (unknown tags / attributes are kept)
 */

class Project_class : public QObject
{
    Q_OBJECT

    Q_PROPERTY(bool         canUndo        READ canUndo        NOTIFY undoStateChanged)
    Q_PROPERTY(bool         canRedo        READ canRedo        NOTIFY undoStateChanged)
    Q_PROPERTY(QString      undoText       READ undoText       NOTIFY undoStateChanged)
    Q_PROPERTY(QString      redoText       READ redoText       NOTIFY undoStateChanged)
    Q_PROPERTY(bool         modified       READ isModified     NOTIFY modifiedChanged )
    Q_PROPERTY(QVariantMap  info           READ info           NOTIFY infoChanged     )
    Q_PROPERTY(QVariantList pageList       READ pageList       NOTIFY pagesChanged    )
    Q_PROPERTY(int          pageCount      READ pageCount      NOTIFY pagesChanged    )
    Q_PROPERTY(int          pageActv       READ pageActv       NOTIFY pageActvChanged WRITE setPageActv)
    Q_PROPERTY(QObject      *tree          READ tree           NOTIFY treeChanged     )
    Q_PROPERTY(QVariantMap  properties     READ properties     NOTIFY propertiesChanged)


private: /* Typedefs and enums */
    typedef SchemaManager_class::NodeType_s     NodeType_s;
    typedef SchemaManager_class::Property_s     Property_s;

private: /* Members */
    QString                        m_str_ProjectPath;
    QString                        m_str_ProjectDir;

    XmlNode_class                 *m_ptr_Root       = nullptr;
    XmlNode_class                 *m_ptr_ActivePage = nullptr;
    XmlNode_class                 *m_ptr_Program    = nullptr;

    QHash<XmlNode_class*, XmlNode_class*> m_hash_SelectedItems;
    XmlNode_class                 *m_ptr_Properties = nullptr;
    ProjectTree_class             *m_ptr_Tree       = nullptr;
    QHash<QUuid, XmlNode_class *>  m_hash_NodeByIUuid;
    QHash<QUuid, Page_class    *>  m_hash_PageByIUuid;
    QUndoStack                     m_UndoStack;


private: /* Functions */
    friend class InsertNodeCmd;
    friend class RemoveNodeCmd;
    friend class MoveNodeCmd;
    friend class SetAttributeCmd;
    /* Document primitives - only called by the undo commands */
    void insertNode  (XmlNode_class *parent, XmlNode_class *node, int row);
    void takeNode    (XmlNode_class *node,   bool moving = false);
    void setAttribute(XmlNode_class *node,   const QString &tag, const QString &value);
    void rmAttribute (XmlNode_class *node,   const QString &tag);

    void indexNode  (XmlNode_class *node);
    void unIndexNode(XmlNode_class *node);
    void touchPage  (XmlNode_class *node);

    QString uniqueTitle(XmlNode_class *parent, const QString &base);
    void    setDocument(XmlNode_class *root);

    XmlNode_class *createNode(XmlNode_class *parent, const NodeType_s *nodeTemplate);

    QVector<XmlNode_class *> pages() const;

public:
    explicit Project_class(QObject *parent = nullptr);
    ~Project_class();

    /* ===== Document access (views / C++) ===== */
    XmlNode_class   *getRoot()                     const;
    XmlNode_class   *getNode(const QUuid   &iUuid) const;
    XmlNode_class   *getNode(const QString &iUuid) const;

    /* ===== File ===== */
    bool newDocument(const QString &title);
    bool load(const QString &projectPath);
    bool save();
    bool saveAs(const QString &folderPath);

    bool         isModified()       const;
    bool         hasFile()          const;
    bool         canUndo()          const;
    bool         canRedo()          const;
    QString      undoText()         const;
    QString      redoText()         const;
    int          pageCount()        const;
    int          pageActv()         const;
    QVariantList pageList();
    QVariantMap  info()             const;

    QObject     *tree()             const;
    QVariantMap  properties()       const;

    QString      getPath()          const;
    QString      getDir()           const;
    QString      getTitle()         const;

    void         setPageActv(int index);

    Q_INVOKABLE QVariantList getSelectedItems();
    Q_INVOKABLE void         addSelectedItem  (const QString &iUuid);
    Q_INVOKABLE void         setSelectedItem  (const QString &iUuid);
    Q_INVOKABLE bool         isSelectedItem   (const QString &iUuid);
    Q_INVOKABLE void         setPropertiesItem(const QString &iUuid);
    Q_INVOKABLE void         clearSelectedItems();


    /* ===== QML API - every change goes through the undo stack ===== */
    Q_INVOKABLE void undo();
    Q_INVOKABLE void redo();

    /* Pages */
    Q_INVOKABLE int  cmdAddPage   (int index, const QString &title);
    Q_INVOKABLE void cmdRemovePage(int index);
    Q_INVOKABLE void cmdMovePage  (int from, int to);
    Q_INVOKABLE void cmdRenamePage(int index, const QString &title);

    /* Tree nodes and Properties */
    Q_INVOKABLE void cmdAddChild   (const QString &targetIUuid, const QString &templateUuid);
    Q_INVOKABLE bool cmdRemove     (const QString &targetIUuid);
    Q_INVOKABLE void cmdRename     (const QString &targetIUuid, const QString &newTitle);
    Q_INVOKABLE void cmdSetProperty(const QString &targetIUuid, const QString &name, const QVariant &value); // iUuid , name of property and value

    /* Items On Page */
    Q_INVOKABLE QString cmdPlaceBlock (const QString &TypeUuid,    qreal x, qreal y);
    Q_INVOKABLE QString cmdPlaceSignal(const QString &TypeUuid,    qreal x, qreal y);
    Q_INVOKABLE void    cmdMoveItem  (const QString &TargetIUuid, qreal x, qreal y);


signals:
    /* ==== QML ==== */
    void titleChanged();
    void pathChanged();
    void modifiedChanged();
    void undoStateChanged();
    void infoChanged();
    void pagesChanged();
    void pageActvChanged();
    void treeChanged();
    void selectedItemsChanged();
    void propertiesChanged();
    void saveAsRequested();

    /* ==== C++ Views ==== */
    void documentReset();
    void nodeInserted(XmlNode_class *parent, XmlNode_class *node);
    void nodeRemoved (XmlNode_class *parent, XmlNode_class *node);
    void attributeChanged(XmlNode_class *node, const QString &tag);
};

#endif // PROJECT_CLASS_H
