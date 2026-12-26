    else:
        for rule_id, key_fn in _key_functions():
            groups_raw: dict[str, list[int]] = defaultdict(list)
            for index, record in enumerate(records):
                key = key_fn(record)
                if key:
                    groups_raw[key].append(index)
            for members in groups_raw.values():
                if len(members) < 2:
                    continue
                eligible: list[int] = []
                for member in members:
                    blockers = [other for other in eligible if _veto(records, member, other)]
                    if blockers:
                        conflicts.append(
                            {
                                "code": "VETO-ID",
                                "rule": rule_id,
                                "records": (
                                    f"{records[blockers[0]].rec_id},{records[member].rec_id}"
                                ),
                                "decision": "禁止合并",
                            }
                        )
                        continue
                    eligible.append(member)
                if rule_id != "R1" and len(eligible) > 2:
                    conflicts.append(
                        {
                            "code": "REVIEW-MULTI",
                            "rule": rule_id,
                            "records": ",".join(records[m].rec_id for m in eligible),
                            "decision": "转人工复核",
                        }
                    )
                if not eligible:
                    continue
                anchor = eligible[0]
                for member in eligible[1:]:
                    if uf.union(anchor, member):
                        merges += 1