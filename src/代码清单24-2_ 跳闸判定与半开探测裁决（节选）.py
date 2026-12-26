# 编者注：本函数属实现锚点 M03.F01.I02 的实现面（@impl 标注位于同文件 resilience_report 定义处）；half_open 与 closed 两分支按源码顺序连续摘录
        elif state == "half_open":
            success = not primary_fail[index]
            probes_remaining -= 1
            probe_total += 1
            if primary_fail[index]:
                probe_failures += 1
            if probes_remaining <= 0:
                failed_ratio = probe_failures / probe_limit
                if failed_ratio >= half_open_threshold:
                    state = "open"
                    cooldown_remaining = cooldown_requests
                    window.clear()
                    events.append(
                        {
                            "request_index": index,
                            "from": "half_open",
                            "to": "open",
                            "probe_failed_ratio": round(failed_ratio, 6),
                        }
                    )
                else:
                    state = "closed"
                    window.clear()
                    events.append(
                        {
                            "request_index": index,
                            "from": "half_open",
                            "to": "closed",
                            "probe_failed_ratio": round(failed_ratio, 6),
                        }
                    )
        else:
            window.append(primary_fail[index])
            if len(window) > window_size:
                window = window[-window_size:]
            success = not primary_fail[index]
            if len(window) >= min_requests:
                failure_rate = sum(1 for flag in window if flag) / len(window)
                if failure_rate >= threshold:
                    state = "open"
                    cooldown_remaining = cooldown_requests
                    events.append(
                        {
                            "request_index": index,
                            "from": "closed",
                            "to": "open",
                            "failure_rate": round(failure_rate, 6),
                        }
                    )
                    window.clear()