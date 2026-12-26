def select_client(env: Mapping[str, str] | None = None) -> GraderClient:
    """选择评分器客户端：无 key 离线回放；有 key 时三项配置必须齐备（禁默认值兜底）。"""
    source: Mapping[str, str] = os.environ if env is None else env
    api_key = _env_first(source, ("FDE_EVAL_KIT_API_KEY", "LLM_API_KEY"))
    if not api_key:
        return ReplayGraderClient()
    base_url = _env_first(source, ("FDE_EVAL_KIT_BASE_URL", "LLM_BASE_URL"))
    model = _env_first(source, ("FDE_EVAL_KIT_MODEL", "LLM_MODEL"))
    if not base_url or not model:
        raise ConfigError(
            "已设置 API key，但缺少 base_url 或 model（FDE_EVAL_KIT_* 或 LLM_*；"
            "禁止 env 默认值兜底）"
        )
    return HttpModelGraderClient(api_key=api_key, base_url=base_url, model=model)