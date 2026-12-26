def _veto(records: Sequence[EntityRecord], left: int, right: int) -> bool:
    a, b = records[left].customer_id, records[right].customer_id
    return bool(a) and bool(b) and a != b

def _key_functions() -> tuple[tuple[str, Callable[[EntityRecord], str]], ...]:
    return (
        ("R1", lambda r: r.customer_id.strip()),
        ("R2", lambda r: normalize_email(r.email)),
        ("R3", lambda r: normalize_phone(r.phone)),
        (
            "R4",
            lambda r: (
                f"{normalize_name(r.name)}|{r.region.strip().lower()}"
                if normalize_name(r.name)
                else ""
            ),
        ),
    )