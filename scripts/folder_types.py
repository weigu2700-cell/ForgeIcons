"""蓝色和黄色主题的目录定义。字段依次为名称、颜色、图形和目录别名。"""

FOLDERS = [
    ("source", "#66A9E8", "code", "src source sources 源码"),
    ("components", "#6EBFC2", "grid", "components component widgets ui controls 组件"),
    ("views", "#81B0E2", "window", "views view pages page screens screen layouts layout 页面 布局"),
    ("api", "#71B6CD", "link", "api apis endpoints requests request http rpc 接口"),
    ("services", "#8AACE0", "cloud", "services service server backend 服务"),
    ("hooks", "#B895D8", "link", "hooks hook composables composable"),
    (
        "utils",
        "#A1AECC",
        "wrench",
        "utils util helpers helper tools tool common shared lib libs 工具 公共",
    ),
    ("store", "#AA9EDB", "database", "store stores state pinia vuex redux 状态"),
    ("router", "#C29AD7", "route", "router routers routes route navigation 路由"),
    (
        "assets",
        "#D5AB73",
        "image",
        "assets asset public static media resources resource images image img icons icon 资源 图片",
    ),
    (
        "styles",
        "#C49ACC",
        "palette",
        "styles style css scss sass less themes theme tokens 样式 主题",
    ),
    (
        "types",
        "#80A9DD",
        "TS",
        "types typings interfaces interface dto dtos entities entity models model "
        "schemas schema 类型 模型",
    ),
    ("config", "#A4AEC5", "gear", "config configs configuration settings .vscode .idea 配置 设置"),
    (
        "tests",
        "#96C38D",
        "test",
        "tests test __tests__ __mocks__ mocks mock fixtures fixture e2e cypress playwright 测试",
    ),
    (
        "docs",
        "#98AECA",
        "book",
        "docs doc documentation wiki examples example samples sample 文档 示例",
    ),
    ("scripts", "#9CC3A3", "terminal", "scripts script bin cli 脚本"),
    (
        "packages",
        "#C9AD78",
        "cube",
        "packages package modules module features feature plugins plugin "
        "extensions extension 模块 插件",
    ),
    (
        "dependencies",
        "#B5AC8E",
        "cube",
        "node_modules vendor vendors .pnpm .yarn .pub-cache oh_modules 依赖",
    ),
    (
        "build",
        "#B5AE9C",
        "layers",
        "dist build builds out output coverage .next .nuxt .output .cache target generated 产物",
    ),
    ("git", "#D79D83", "git", ".git .github .gitlab .husky"),
    (
        "database",
        "#82B8BD",
        "database",
        "db database databases prisma migrations migration seed seeds 数据库",
    ),
    (
        "auth",
        "#C5A1AE",
        "lock",
        "auth authentication authorization permissions permission roles role "
        "guards guard security acl rbac 权限 认证 角色",
    ),
    (
        "users",
        "#8BB5D0",
        "users",
        "user users account accounts profile profiles member members 用户 账号 会员",
    ),
    (
        "dashboard",
        "#89B9D3",
        "chart",
        "dashboard dashboards home overview workspace 工作台 首页 看板",
    ),
    (
        "reports",
        "#93AACF",
        "chart",
        "report reports reporting analytics statistics analysis bi 报表 统计 分析",
    ),
    (
        "workflow",
        "#AE9BD3",
        "route",
        "workflow workflows approval approvals audit audits bpm process-flow 流程 审批 审核",
    ),
    (
        "messages",
        "#C8AD77",
        "bell",
        "message messages notification notifications notice notices inbox 消息 通知",
    ),
    (
        "i18n",
        "#8FBEAA",
        "globe",
        "i18n locales locale lang langs languages translations 国际化 多语言",
    ),
    ("business", "#9EACCF", "grid", "business biz domain domains erp 业务"),
    (
        "sales",
        "#8FBA8A",
        "chart",
        "sales sale selling sales-order sales-orders salesorder salesorders "
        "sales_order sales_orders so 销售 销售管理 销售订单",
    ),
    (
        "purchase",
        "#D2B17C",
        "cart",
        "purchase purchases purchasing procurement purchase-order purchase-orders "
        "purchaseorder purchaseorders purchase_order purchase_orders po 采购 采购管理 采购订单",
    ),
    (
        "inventory",
        "#85B8BF",
        "cube",
        "inventory inventories stock stocks stocktaking stock-take stocktake 库存 库存管理 盘点",
    ),
    (
        "warehouse",
        "#88AEE0",
        "warehouse",
        "warehouse warehouses warehousing wms location locations "
        "bin-location bins 仓库 仓储 库位 仓库管理",
    ),
    (
        "inbound",
        "#8BB7A7",
        "truck",
        "inbound receipt receipts receiving stock-in stockin stock_in "
        "goods-receipt 入库 收货 入库管理",
    ),
    (
        "outbound",
        "#C1A1CD",
        "truck",
        "outbound dispatch delivery deliveries shipping shipment shipments "
        "stock-out stockout stock_out 出库 发货 出库管理",
    ),
    (
        "transfer",
        "#A5ABD7",
        "route",
        "transfer transfers stock-transfer stocktransfer stock_transfer 调拨 库存调拨",
    ),
    (
        "production",
        "#86ADD8",
        "factory",
        "production manufacturing manufacture mfg mes workshop workshops "
        "shopfloor shop-floor 生产 生产管理 制造 车间",
    ),
    (
        "bom",
        "#95BC9D",
        "tree",
        "bom boms mbom ebom bill-of-materials billofmaterials bill_of_materials 物料清单 产品结构",
    ),
    (
        "planning",
        "#B4A1D7",
        "calendar",
        "mrp mrp2 mps aps planning plans plan scheduling schedule schedules "
        "production-plan productionplan production_plan 计划 排产 生产计划 物料需求计划",
    ),
    (
        "workorder",
        "#D2B583",
        "clipboard",
        "workorder workorders work-order work-orders work_order work_orders "
        "wo mo production-order productionorder 工单 生产工单 制令",
    ),
    (
        "routing",
        "#98AFD4",
        "route",
        "routing routings process processes technology technological-process "
        "craft crafts operations operation 工艺 工序 工艺路线",
    ),
    (
        "quality",
        "#91BF9B",
        "shield",
        "quality qc qa qms iqc ipqc fqc oqc inspection inspections "
        "quality-control qualitycontrol quality_control 质量 质检 品质 检验 来料检验",
    ),
    (
        "equipment",
        "#A4B2C7",
        "gear",
        "equipment equipments machine machines device devices "
        "assets-management assetmanagement asset_management eam 设备 设备管理 资产 资产管理",
    ),
    (
        "maintenance",
        "#CAA686",
        "wrench",
        "maintenance repair repairs servicing upkeep tpm 保养 维修 点检 设备维护",
    ),
    (
        "materials",
        "#BCB787",
        "layers",
        "material materials raw-materials rawmaterials raw_materials item items "
        "sku skus mdm master-data masterdata master_data 物料 物料管理 基础资料 主数据",
    ),
    (
        "products",
        "#8EBCAA",
        "cube",
        "product products goods finished-goods finishedgoods finished_goods "
        "semi-finished 半成品 成品 产品 商品",
    ),
    (
        "supplier",
        "#C4AC87",
        "truck",
        "supplier suppliers vendor-management vendormanagement vendor_management 供应商 供应商管理",
    ),
    ("customer", "#9CB9D6", "user", "customer customers client clients crm 客户 客户管理"),
    (
        "finance",
        "#96BA91",
        "money",
        "finance financial accounting accountancy payment payments settlement "
        "settlements cost costs costing ar ap gl 财务 财务管理 核算 成本 收款 付款",
    ),
    (
        "invoice",
        "#CAB27F",
        "document",
        "invoice invoices billing bills voucher vouchers 发票 账单 凭证",
    ),
    (
        "orders",
        "#B7A5D0",
        "clipboard",
        "order orders quotation quotations quote quotes contract contracts 订单 报价 合同",
    ),
    ("logistics", "#93B9BF", "truck", "logistics transport transportation fleet tms 物流 运输"),
    (
        "traceability",
        "#B6ACC9",
        "scan",
        "trace traceability tracking batch batches lot lots serial serials "
        "barcode barcodes qrcode genealogy 追溯 批次 序列号 条码",
    ),
    (
        "subcontract",
        "#BAABC8",
        "puzzle",
        "subcontract subcontracting outsource outsourcing external-processing "
        "externalprocessing 委外 外协 委外加工",
    ),
    ("scrap", "#C59E9C", "recycle", "scrap scraps waste rejects rework recycle 报废 废料 返工"),
    (
        "hr",
        "#B8A7CF",
        "users",
        "hr hrm employee employees staff personnel attendance organization "
        "organizations org department departments 人事 员工 组织 部门 考勤",
    ),
    (
        "attachments",
        "#ABB6C9",
        "document",
        "files file uploads upload downloads download attachments attachment "
        "templates template 文件 附件 模板",
    ),
    ("mobile", "#80B7D9", "flutter", "flutter .dart_tool dart mobile ios android 移动端"),
    ("harmony", "#89ADE1", "H", "ets harmony harmonyos ohos hvigor entry features-ets 鸿蒙"),
    ("logs", "#ADB1BA", "clock", "logs log history histories journal journals 日志 历史"),
]
