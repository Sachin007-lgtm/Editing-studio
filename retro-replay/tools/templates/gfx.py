"""Drawn graphics for this episode only. Same form as tools/graphics.py, which holds the shared ones and the helpers:
each g_<name>(x) gets x.i (id prefix), x.t (start), x.d (length), x.cue(word) -> time, and returns (html, js).
Use it in edit.py as G("<name>"). A g_<name> here overrides the shared one of the same name.
Statistic graphics need a src("Source: ...") line. Ids inside a graphic must start with x.i."""
from graphics import *   # bg, head, hin, src, svg, fr, pop, draw, drift, txt, line, car, wagon, hatch, _bars, colours RED MUS CRE PET INK BRO


# Example: a bar chart with a heading and a source line (copy, rename, change the numbers).
# Bars rise one after another; each row is (label, value, time it appears).
# def g_example(x):
#     data = [("1980", 51091), ("1985", 43825), ("1990", 44599)]
#     b, js = _bars(x, [(y, v, x.t + .4 + .35 * k) for k, (y, v) in enumerate(data)], 51091, lambda v: f"{v:,}", hgt=560)
#     return (bg("mustard") + head(x, "Traffic deaths in America", y=80, s=94) + svg(f'<g id="{x.i}g">{b}</g>') + src("Source: NHTSA"),
#             hin(x) + js + drift(x))
# More patterns in tools/graphics.py (E01 examples): g_deaths, g_leadcurve, g_rate (charts); g_bantime (year list);
# g_latency (timeline); g_states (law adoption); g_tank, g_mph, g_wink (labelled car drawings); g_napkin, g_ticket (paper props);
# g_grid / g_tally7 / g_tally20 (countdown grid, uses NAMES + THUMBS); g_comments; g_subscribe (says the channel name).
