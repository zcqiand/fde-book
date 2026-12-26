# @impl M02.F01.I01
ANOMALY_KINDS: tuple[str, ...] = (
    "missing_required_column",
    "renamed_column",
    "duplicate_header_column",
    "extra_unknown_column",
    "bom_prefix",
    "delimiter_swap",
    "truncated_rows",
    "type_mismatch_value",
    "null_in_required",
    "bad_date_format",
    "invalid_enum_value",
    "swapped_columns",
)
_ROW_LEVEL_KINDS = {
    "truncated_rows",
    "type_mismatch_value",
    "null_in_required",
    "bad_date_format",
    "invalid_enum_value",
    "swapped_columns",
}