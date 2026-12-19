#ifndef SCHEMAMANAGER_H
#define SCHEMAMANAGER_H

#include <QObject>
#include <QHash>
#include <QVector>
#include <QUuid>
#include <QVariantMap>
#include <QColor>

#include "../Document/xmlnode.h"

class SchemaManager_class : public QObject
{
    Q_OBJECT
public: /* Typedef and enums */
    struct Variant_s {
        QString Data;
        QString Text;
        QString Icon;
    };

    struct Property_s {
        QString TagName;
        QString Title;
        QString Type;
        QString Default;
        QString Unit;
        QString Docs;
        QString Ref;            // Type="Ref": TagName of the nodes offered as variants
        bool    ReadOnly = false;
        bool    Hidden   = false;
        QVector<Variant_s> Variants;
    };

    struct PortVariant_s {
        QString Data;
        QString Text;
    };

    struct PortDefinition_s {
        QString ShortName;
        QString Title;
        QString DataType;
        QString Default;
        QString Unit;
        QString Docs;
        bool    Visible = false;
        QVector<PortVariant_s> Variants;
    };

    struct PropertyGroup_s{
        QString Title;
        QVector<Property_s> Properties;
    };

    struct Child_s {
        QUuid   Uuid;
        QString Title;
        bool    Mandatory = false;
        bool    Visible   = false;
    };

    struct NodeType_s {
        QUuid   Uuid;
        QString TagName;
        QString Title;
        QString Icon;
        QString MenuName;
        QString Description;
        QString IoType;
        QString DataType;
        QColor  Color;
        int     Max     = -1; // Max number of children (e.g. one protocol per port)
        bool    Section = false;
        bool    Hidden  = false;
        bool    Editable= true;
        double  Width   = 200;
        QVector<PortDefinition_s> Inputs;
        QVector<PortDefinition_s> Outputs;
        QVector<PropertyGroup_s > PropertyGroups;
        QVector<Child_s         > Children;
    };

private: /* Members   */
    QVector<NodeType_s *>       m_vec_NodeTypes;
    QHash<QUuid,   NodeType_s*> m_hash_NodeTypeByUuid;
    QHash<QString, NodeType_s*> m_hash_NodeTypeByTag;
public:  /* Members   */

private: /* Functions */
    void loadFile(const QString &filePath);
    bool parse   (const XmlNode_class *node, const QString &source);

public:  /* Functions */
    explicit SchemaManager_class(QObject *parent = nullptr);
    ~SchemaManager_class();

    void begin();

    const NodeType_s *getNode(const QUuid   &uuid)       const;
    const NodeType_s *getNode(const QString &tagName)    const;
    const NodeType_s *getNode(const XmlNode_class *node) const;

    /* NodeTypes with Section="true" - created automatically under RootDevice */
    QVector<const NodeType_s *> sections() const;
};

extern SchemaManager_class S_SchemaManager;

#endif // SCHEMAMANAGER_H
