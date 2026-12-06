# -*- coding: utf-8 -*-
"""Чисті helper-и операцій над datetime-інтервалами."""


def _merge_dt_intervals(intervals):
    cleaned=sorted(
        [(a,b) for a,b in intervals if a is not None and b is not None and b>a],
        key=lambda x:x[0]
    )
    if not cleaned:
        return []
    out=[list(cleaned[0])]
    for a,b in cleaned[1:]:
        if a <= out[-1][1]:
            if b > out[-1][1]:
                out[-1][1]=b
        else:
            out.append([a,b])
    return [(a,b) for a,b in out]


def _subtract_dt_intervals(base_start, base_end, covered):
    """Повертає частини base, які не перекриті covered."""
    pieces=[(base_start,base_end)]
    for ca,cb in _merge_dt_intervals(covered):
        new=[]
        for a,b in pieces:
            if cb<=a or ca>=b:
                new.append((a,b))
                continue
            if ca>a:
                new.append((a,min(ca,b)))
            if cb<b:
                new.append((max(cb,a),b))
        pieces=[x for x in new if x[1]>x[0]]
        if not pieces:
            break
    return pieces
