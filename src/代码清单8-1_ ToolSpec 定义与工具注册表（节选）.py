@dataclass(frozen=True)
class ToolSpec:
    name: str
    category: str
    read_scope: str
    write_scope: str
    side_effect: str
    reversibility: str
    sensitivity: str
    description: str


# @impl M01.F01.I01
TOOL_REGISTRY: tuple[ToolSpec, ...] = (
    ToolSpec(
        "read_file",
        "read",
        "workspace/**",
        "NONE",
        "无",
        "可逆",
        "内部",
        "读取工作区文件内容",
    ),
    ToolSpec(
        "list_dir",
        "read",
        "workspace",
        "NONE",
        "无",
        "可逆",
        "内部",
        "列出工作区目录条目",
    ),
    ToolSpec(
        "search_docs",
        "read",
        "workspace/**",
        "NONE",
        "无",
        "可逆",
        "内部",
        "在工作区文档中按关键词检索",
    ),
    ToolSpec(
        "query_metrics",
        "read",
        "metrics/**",
        "NONE",
        "无",
        "可逆",
        "内部",
        "查询指标聚合结果",
    ),
    ToolSpec(
        "read_email",
        "read",
        "inbox/**",
        "NONE",
        "无",
        "可逆",
        "敏感",
        "读取收件箱邮件正文",
    ),
)
# 其余 11 条 ToolSpec 同构，全表见表 8-1