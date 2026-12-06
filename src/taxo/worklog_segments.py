# -*- coding: utf-8 -*-
"""Pure worklog segment normalization and integrity helpers.

Behavior-preserving extraction from main.py for Issue #290.
No Tk, SQL, workspace paths, storage or mutable application state live here.
"""
from duration_values import minutes_hhmm
from route_schedule import time_to_minutes


def _record_value(record, key, default=""):
    """Read sqlite Row/dict values without forcing callers to care about the row type."""
    if record is None:
        return default
    try:
        if key in record.keys():
            return record[key]
    except Exception:
        pass
    if isinstance(record, dict):
        return record.get(key, default)
    return default

def interval_within(inner_start, inner_end, outer_start, outer_end):
    """True, якщо внутрішній HH:MM-інтервал повністю лежить у зовнішньому.

    Коректно працює і для переходу через північ. Порожній внутрішній
    інтервал означає відсутність керування і теж є допустимим.
    """
    if not (inner_start or "").strip() and not (inner_end or "").strip():
        return True
    if not (inner_start or "").strip() or not (inner_end or "").strip():
        return False
    os=time_to_minutes(outer_start); oe=time_to_minutes(outer_end)
    if oe<=os: oe+=1440
    ins=time_to_minutes(inner_start); ine=time_to_minutes(inner_end)
    if ine<=ins: ine+=1440
    for shift in (0,1440,-1440):
        a=ins+shift; b=ine+shift
        if os <= a and b <= oe:
            return True
    return False

def _segment_work_pair(r):
    ws=(r["work_start_time"] if "work_start_time" in r.keys() else "") or r["start_time"]
    we=(r["work_end_time"] if "work_end_time" in r.keys() else "") or r["end_time"]
    return ws,we

def segments_summary(segments):
    if not segments:
        return ""
    parts=[]
    for r in segments:
        ws,we=_segment_work_pair(r)
        ds=(r["start_time"] or "").strip(); de=(r["end_time"] or "").strip()
        work=f"роб. {ws}-{we}" if ws and we else "роб. —"
        drive=f"кер. {ds}-{de}" if ds and de else "кер. —"
        parts.append(f"{work}; {drive}")
    return " / ".join(parts)

def normalized_segment_intervals(segments, pair="work"):
    """Return exact segment intervals as absolute minutes in editor order.

    Day rollover is inferred from a rollback of the *start* clock relative to
    the previous segment start. Crucially, a start such as 15:30 after a
    14:10–15:45 segment stays on the same day and is therefore recognized as
    a 15-minute overlap instead of being turned into a fake 23:45 gap.
    """
    out=[]
    previous_start=None
    for index,r in enumerate(segments or []):
        if pair=="drive":
            a=str(_record_value(r,"start_time","") or "").strip()
            b=str(_record_value(r,"end_time","") or "").strip()
        else:
            a,b=_segment_work_pair(r)
            a=str(a or "").strip(); b=str(b or "").strip()
        if not a or not b:
            continue
        start=time_to_minutes(a)
        while previous_start is not None and start < previous_start:
            start += 24*60
        end=time_to_minutes(b)+(start//(24*60))*(24*60)
        while end <= start:
            end += 24*60
        out.append({
            "index":index,
            "start":start,
            "end":end,
            "start_text":a,
            "end_text":b,
        })
        previous_start=start
    return out

def segment_overlap_details(segments, pair="work"):
    intervals=normalized_segment_intervals(segments,pair=pair)
    if len(intervals)<2:
        return []
    overlaps=[]
    active=intervals[0]
    active_end=active["end"]
    for current in intervals[1:]:
        if current["start"] < active_end:
            overlaps.append({
                "left_index":active["index"],
                "right_index":current["index"],
                "left_start":active["start_text"],
                "left_end":active["end_text"],
                "right_start":current["start_text"],
                "right_end":current["end_text"],
                "minutes":min(active_end,current["end"])-current["start"],
            })
        if current["end"] > active_end:
            active=current
            active_end=current["end"]
    return overlaps

def segments_union_minutes(segments, pair="work"):
    intervals=normalized_segment_intervals(segments,pair=pair)
    if not intervals:
        return 0
    merged=[]
    for item in intervals:
        start=item["start"]; end=item["end"]
        if not merged or start > merged[-1][1]:
            merged.append([start,end])
        else:
            merged[-1][1]=max(merged[-1][1],end)
    return sum(end-start for start,end in merged)

def segments_overlap_minutes(segments, pair="work"):
    intervals=normalized_segment_intervals(segments,pair=pair)
    raw=sum(item["end"]-item["start"] for item in intervals)
    return max(0,raw-segments_union_minutes(segments,pair=pair))

def gaps_minutes(segments, pair="work"):
    intervals=normalized_segment_intervals(segments,pair=pair)
    if len(intervals)<2:
        return []
    out=[]
    current_end=intervals[0]["end"]
    for item in intervals[1:]:
        if item["start"] > current_end:
            out.append(item["start"]-current_end)
        current_end=max(current_end,item["end"])
    return out

def gaps_summary(segments, pair="work"):
    return ", ".join(minutes_hhmm(x) for x in gaps_minutes(segments,pair=pair))

def segment_overlap_message(segments, pair="work"):
    details=segment_overlap_details(segments,pair=pair)
    if not details:
        return ""
    first=details[0]
    return (
        f"частини №{first['left_index']+1} "
        f"({first['left_start']}–{first['left_end']}) і "
        f"№{first['right_index']+1} "
        f"({first['right_start']}–{first['right_end']}) "
        f"перекриваються на {minutes_hhmm(first['minutes'])}"
    )

def segment_integrity_issues(segments):
    """Validate one exact multi-part scenario without changing stored data."""
    segments=list(segments or [])
    issues=[]

    for pair,label in (("work","Робочий час"),("drive","Керування")):
        try:
            overlaps=segment_overlap_details(segments,pair=pair)
        except Exception as exc:
            issues.append({
                "kind":"invalid_time",
                "label":label,
                "minutes":0,
                "message":f"{label}: некоректний час ({exc})",
            })
            continue
        for item in overlaps:
            issues.append({
                "kind":f"{pair}_overlap",
                "label":label,
                "minutes":int(item["minutes"]),
                "message":(
                    f"{label}: частини №{item['left_index']+1} "
                    f"({item['left_start']}–{item['left_end']}) і "
                    f"№{item['right_index']+1} "
                    f"({item['right_start']}–{item['right_end']}) "
                    f"перекриваються на {minutes_hhmm(item['minutes'])}"
                ),
            })

    for index,row in enumerate(segments,1):
        ds=str(_record_value(row,"start_time","") or "").strip()
        de=str(_record_value(row,"end_time","") or "").strip()
        ws,we=_segment_work_pair(row)
        ws=str(ws or "").strip(); we=str(we or "").strip()

        if not any((ds,de,ws,we)):
            issues.append({
                "kind":"empty_segment",
                "label":"Порожня частина",
                "minutes":0,
                "message":f"Частина №{index}: не задано жодних часових меж.",
            })
            continue

        if bool(ds) != bool(de):
            issues.append({
                "kind":"incomplete_drive",
                "label":"Керування",
                "minutes":0,
                "message":f"Частина №{index}: неповна пара часу керування ({ds or '—'}–{de or '—'}).",
            })
        if bool(ws) != bool(we):
            issues.append({
                "kind":"incomplete_work",
                "label":"Робочий час",
                "minutes":0,
                "message":f"Частина №{index}: неповна пара робочого часу ({ws or '—'}–{we or '—'}).",
            })
        if ds and de and ws and we:
            try:
                if not interval_within(ds,de,ws,we):
                    issues.append({
                        "kind":"drive_outside_work",
                        "label":"Керування поза роботою",
                        "minutes":0,
                        "message":(
                            f"Частина №{index}: керування {ds}–{de} "
                            f"не повністю лежить у робочому інтервалі {ws}–{we}."
                        ),
                    })
            except Exception as exc:
                issues.append({
                    "kind":"invalid_time",
                    "label":"Некоректний час",
                    "minutes":0,
                    "message":f"Частина №{index}: {exc}",
                })

    # Keep messages stable and unique if one malformed interval is noticed by
    # more than one validation rule.
    unique=[]
    seen=set()
    for issue in issues:
        key=(issue["kind"],issue["message"])
        if key in seen:
            continue
        seen.add(key)
        unique.append(issue)
    return unique
