"""Create fresh rule lists for every build, including optional language rules."""

import agent_and_backend_art
import python_backend
from file_types import FILES
from folder_types import FOLDERS
from project import ROOT, read_json

BRAND_ART = read_json(ROOT / "scripts/brand-art.json")
SOLID_ART = read_json(ROOT / "scripts/solid-art.json")
BUSINESS_CATEGORIES = "api services hooks utils store router types config auth users dashboard reports workflow messages business sales purchase inventory warehouse inbound outbound transfer production bom planning workorder routing quality equipment maintenance materials products supplier customer finance invoice orders logistics traceability".split()

CODE_EXTS = "ts js mts cts mjs cjs tsx jsx ets dart vue".split()

ROLE_SUFFIXES = {
    "api": "api request http",
    "services": "service controller resolver middleware",
    "hooks": "hook composable",
    "utils": "util utils helper",
    "store": "store state reducer slice",
    "router": "route routes router",
    "types": "type types interface dto entity model schema",
    "config": "config",
    "auth": "guard auth permission",
}


def business_files(folders):
    for category, color, _, aliases in folders:
        if category not in BUSINESS_CATEGORIES:
            continue

        icon = "business-" + category

        # 生成角色后缀匹配模式，如 order.service.ts
        suffixes = [
            f"{role}.{ext}"
            for role in ROLE_SUFFIXES.get(category, "").split()
            for ext in CODE_EXTS
            if ext != "vue"
        ]

        # 精确匹配别名，如 purchase.ts、inventory.js
        exact = [
            f"{alias}.{ext}"
            for alias in aliases.split()
            if not alias.startswith(".")
            for ext in CODE_EXTS
        ]

        # 常见的 camelCase 组合式函数及显式 ERP 服务 / API 文件名
        if category in (
            "auth",
            "users",
            "store",
            "router",
            "purchase",
            "sales",
            "inventory",
            "orders",
        ):
            exact += [
                f"use{alias}.{ext}"
                for alias in aliases.split()
                if alias.isascii() and alias.isalpha()
                for ext in ("ts", "js")
            ]

        erp_categories = (
            "sales purchase inventory warehouse production bom planning workorder "
            "quality materials products supplier customer finance invoice orders"
        ).split()
        if category in erp_categories:
            exact += [
                f"{alias}.{role}.{ext}"
                for alias in aliases.split()
                for role in ("api", "service", "model", "store")
                for ext in ("ts", "js")
            ]

        row = (icon, color, icon, " ".join(suffixes), " ".join(exact), "")
        yield row


def create_catalog():
    files, folders = list(FILES), list(FOLDERS)
    art = read_json(ROOT / "scripts/folder-art.json")
    art["harmony"] = {**BRAND_ART["harmony"], "color": "#1F69FF"}
    for name in ("link", "bolt", "layers", "clipboard", "terminal", "clock", "lock", "shield"):
        if name not in art:
            art[name] = {**SOLID_ART[name], "color": "#95AEC5"}
    python_backend.configure(files, folders, art)
    agent_and_backend_art.configure(files, folders, art)
    files.extend(business_files(folders))
    return files, folders, art
