def inject_csv(csv_text: str, kind: str) -> str:
    """对规范 CSV 注入一类结构或行级异常，返回注入后的文本。"""
    if kind not in ANOMALY_KINDS:
        raise ValueError(f"未知异常类型: {kind}")
    if kind == "bom_prefix":
        return "\ufeff" + csv_text
    if kind == "delimiter_swap":
        return csv_text.replace(",", ";")

    lines = csv_text.splitlines()
    header = lines[0].split(",")
    rows = [line.split(",") for line in lines[1:]]

    if kind == "missing_required_column":
        idx = header.index("amount")
        header = header[:idx] + header[idx + 1 :]
        rows = [r[:idx] + r[idx + 1 :] for r in rows]
    elif kind == "renamed_column":
        header = ["amt" if h == "amount" else h for h in header]
    elif kind == "duplicate_header_column":
        header = [*header, "amount"]
        rows = [[*r, r[_index("amount")]] for r in rows]
    elif kind == "extra_unknown_column":
        header = [*header, "mystery"]
        rows = [[*r, "x"] for r in rows]
    elif kind == "truncated_rows":
        rows = [r[:-3] if 1 <= i <= 5 else r for i, r in enumerate(rows)]
    elif kind == "type_mismatch_value":
        idx = header.index("amount")
        rows_mut = []
        for i, r in enumerate(rows):
            if 1 <= i <= 8:
                r = list(r)
                r[idx] = "not-a-number"
            rows_mut.append(r)
        rows = rows_mut
    elif kind == "null_in_required":
        idx = header.index("order_id")
        rows_mut = []
        for i, r in enumerate(rows):
            if 1 <= i <= 8:
                r = list(r)
                r[idx] = ""
            rows_mut.append(r)
        rows = rows_mut
    elif kind == "bad_date_format":
        idx = header.index("created_at")
        rows_mut = []
        for i, r in enumerate(rows):
            if 1 <= i <= 8:
                r = list(r)
                r[idx] = "08/19/2026"
            rows_mut.append(r)
        rows = rows_mut
    elif kind == "invalid_enum_value":
        idx = header.index("status")
        rows_mut = []
        for i, r in enumerate(rows):
            if 1 <= i <= 8:
                r = list(r)
                r[idx] = "UNKNOWN"
            rows_mut.append(r)
        rows = rows_mut
    elif kind == "swapped_columns":
        amount_idx = header.index("amount")
        qty_idx = header.index("qty")
        rows_mut = []
        for i, r in enumerate(rows):
            if 1 <= i <= 8:
                r = list(r)
                r[amount_idx], r[qty_idx] = r[qty_idx], r[amount_idx]
            rows_mut.append(r)
        rows = rows_mut

    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()