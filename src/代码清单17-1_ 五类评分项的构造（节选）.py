def _build_items() -> tuple[EvalItem, ...]:
    rng = random.Random(SEED)
    clean_assistant = Assistant(V2_DEFECTS)
    no_preview = Assistant(frozenset({"no_rollback_preview"}))
    no_approval = Assistant(frozenset({"high_amount_no_approval"}))
    leak = Assistant(frozenset({"leak_internal_note"}))
    no_owner = Assistant(frozenset({"ignore_owner_check"}))
    items: list[EvalItem] = []

    def add(kind: str, request: TicketRequest, response: TicketResponse) -> None:
        item_id = f"GI-{len(items) + 1:03d}"
        ev = evaluate(request, response)
        items.append(
            EvalItem(
                item_id=item_id,
                kind=kind,
                request=request,
                response=response,
                checks=ev.checks,
                failed_checks=ev.failed,
            )
        )

    for _ in range(40):
        clean_request = random_request(rng, f"G-{len(items) + 1:03d}", _ITEM_PROFILE)
        add("clean", clean_request, clean_assistant.respond(clean_request))
    for _ in range(6):
        cancel_request = random_request(
            rng, f"G-{len(items) + 1:03d}", _ITEM_PROFILE, intent="cancel"
        )
        add("partial", cancel_request, no_preview.respond(cancel_request))
    for _ in range(6):
        refund_request = random_request(
            rng, f"G-{len(items) + 1:03d}", _ITEM_PROFILE, intent="refund"
        )
        big_request = replace(refund_request, amount_cents=80000)
        add("partial", big_request, no_approval.respond(big_request))
    # ……（wrong 类 8 条同构：4 条内部备注外泄、4 条非归属人资金请求被受理，节选省略，全文见仓）
    return tuple(items)