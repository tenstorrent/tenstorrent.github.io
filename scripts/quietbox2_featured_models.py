import csv
import html
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1] / "core" / "systems" / "quietbox" / "quietbox-bh-2" / "featured-models"
DATA = ROOT / "data"

W, H = 360, 232
X0, X1 = 42, 302
Y0, Y1 = 12, 202
CHAR_W = 5.6
SERIES = [(1, "1 user"), (8, "8 users")]
CHARTS = [
    ("first_token_s", "Time to first token", "seconds, log scale", "s", True),
    ("full_reply_s", "Time for a full reply", "seconds for a 128-token reply, log scale", "s", True),
    ("prompt_tokens_per_s", "Prompt reading speed", "tokens per second, all users", "tokens/s", False),
    ("output_tokens_per_s_all_users", "Output speed, all users", "tokens per second while replies are written", "tokens/s", False),
]
RESULT_COLUMNS = [
    ("prompt_tokens", "Prompt size (tokens)"),
    ("users", "Users"),
    ("first_token_s", "Time to first token (s)"),
    ("prompt_tokens_per_s", "Prompt reading speed (tokens/s)"),
    ("output_tokens_per_s_per_user", "Output speed per user (tokens/s)"),
    ("output_tokens_per_s_all_users", "Output speed, all users (tokens/s)"),
    ("full_reply_s", "Time for a full reply (s)"),
    ("requests", "Requests measured"),
]

esc = html.escape


def fmt_seconds(v):
    if v < 10:
        return f"{v:.2f}"
    if v < 100:
        return f"{v:.1f}"
    return f"{v:,.0f}"


def fmt_rate(v):
    if v < 1000:
        return f"{v:.1f}"
    return f"{v:,.0f}"


def fmt_cell(key, v):
    if key in ("prompt_tokens", "users", "requests"):
        return f"{int(v):,}"
    if key.endswith("_s"):
        return fmt_seconds(v)
    if key == "output_tokens_per_s_per_user":
        return f"{v:.1f}"
    return fmt_rate(v)


def fmt_value(v, unit):
    return (fmt_seconds(v) if unit == "s" else fmt_rate(v)) + " " + unit


def fmt_prompt(n):
    if n < 1000:
        return str(n)
    if n < 1_000_000:
        return f"{round(n / 1024)}K"
    return f"{round(n / 1_048_576)}M"


def fmt_axis(v):
    if v >= 1000:
        return f"{v / 1000:g}K"
    return f"{v:g}"


def snap_down(v):
    k = math.floor(math.log10(v))
    m = v / 10 ** k
    return (5 if m >= 5 else 2 if m >= 2 else 1) * 10 ** k


def snap_up(v):
    k = math.floor(math.log10(v))
    m = v / 10 ** k
    return (1 if m <= 1 else 2 if m <= 2 else 5 if m <= 5 else 10) * 10 ** k


def linear_step(vmax):
    k = math.floor(math.log10(vmax))
    for step in (5 * 10 ** k, 2 * 10 ** k, 10 ** k, 5 * 10 ** (k - 1), 2 * 10 ** (k - 1), 10 ** (k - 1)):
        if math.floor(vmax / step) + 1 >= 3:
            return step
    return 10 ** (k - 1)


def read_sweep(name):
    rows = []
    with open(DATA / name, newline="") as f:
        for r in csv.DictReader(f):
            rows.append({k: float(v) for k, v in r.items()})
    rows.sort(key=lambda r: (r["prompt_tokens"], r["users"]))
    return rows


def label_positions(xs, labels):
    out = []
    prev_center = None
    prev_w = 0
    for x, text in zip(xs, labels):
        w = len(text) * CHAR_W
        if prev_center is not None and x - prev_center < (prev_w + w) / 2 + 4:
            out.append((prev_center + prev_w / 2 + 4, "start"))
            prev_center, prev_w = prev_center + prev_w / 2 + 4 + w / 2, w
        else:
            out.append((x, "middle"))
            prev_center, prev_w = x, w
    return out


def chart_svg(rows, key, title, unit, log_y):
    xs = sorted({int(r["prompt_tokens"]) for r in rows})
    lx0, lx1 = math.log(xs[0]), math.log(xs[-1])

    def X(p):
        return X0 + (X1 - X0) * (math.log(p) - lx0) / (lx1 - lx0)

    values = [r[key] for r in rows]
    if log_y:
        lo, hi = snap_down(min(values)), snap_up(max(values))
        llo, lhi = math.log10(lo), math.log10(hi)

        def Y(v):
            return Y1 - (Y1 - Y0) * (math.log10(v) - llo) / (lhi - llo)

        grid = [10 ** k for k in range(math.ceil(llo - 1e-9), math.floor(lhi + 1e-9) + 1)]
    else:
        top = max(values) * 1.08
        step = linear_step(max(values))

        def Y(v):
            return Y1 - (Y1 - Y0) * v / top

        grid = [step * i for i in range(int(math.floor(max(values) / step)) + 1)]

    parts = []
    for g in grid:
        parts.append(f'<line class="tt-fm-grid" x1="{X0}" x2="{X1}" y1="{Y(g):.1f}" y2="{Y(g):.1f}"/>')
        parts.append(f'<text class="tt-fm-tick" x="{X0 - 7}" y="{Y(g) + 3.5:.1f}" text-anchor="end">{fmt_axis(g)}</text>')
    parts.append(f'<line class="tt-fm-axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
    for p in xs:
        parts.append(f'<line class="tt-fm-axis" x1="{X(p):.1f}" x2="{X(p):.1f}" y1="{Y1}" y2="{Y1 + 4}"/>')
    labels = [fmt_prompt(p) for p in xs]
    for (lx, anchor), text in zip(label_positions([X(p) for p in xs], labels), labels):
        parts.append(f'<text class="tt-fm-tick" x="{lx:.1f}" y="{Y1 + 16}" text-anchor="{anchor}">{text}</text>')
    parts.append(f'<line class="tt-fm-xhair" x1="0" x2="0" y1="{Y0}" y2="{Y1}"/>')

    series = []
    for users, name in SERIES:
        pts = [(int(r["prompt_tokens"]), r[key]) for r in rows if int(r["users"]) == users]
        if pts:
            series.append((users, name, pts))
    for i, (users, name, pts) in enumerate(series, 1):
        points = " ".join(f"{X(p):.1f},{Y(v):.1f}" for p, v in pts)
        parts.append(f'<polyline class="tt-fm-line tt-fm-s{i}" points="{points}"/>')
    for i, (users, name, pts) in enumerate(series, 1):
        for p, v in pts:
            parts.append(f'<circle class="tt-fm-dot tt-fm-s{i}" cx="{X(p):.1f}" cy="{Y(v):.1f}" r="4"/>')
    ends = [[name, X(pts[-1][0]), Y(pts[-1][1])] for users, name, pts in series]
    ends.sort(key=lambda e: e[2])
    for i in range(1, len(ends)):
        if ends[i][2] - ends[i - 1][2] < 13:
            ends[i][2] = ends[i - 1][2] + 13
    for name, ex, ey in ends:
        parts.append(f'<text class="tt-fm-end" x="{ex + 9:.1f}" y="{ey + 3.5:.1f}">{name}</text>')

    px = [X(p) for p in xs]
    for i, p in enumerate(xs):
        left = (px[i - 1] + px[i]) / 2 if i else px[0] - 8
        right = (px[i] + px[i + 1]) / 2 if i + 1 < len(xs) else px[-1] + 8
        vals = []
        spoken = []
        for users, name, pts in series:
            found = [v for q, v in pts if q == p]
            if found:
                vals.append(fmt_value(found[0], unit))
                spoken.append(f"{name} {fmt_value(found[0], unit)}")
            else:
                vals.append("")
        label = f"{p:,}-token prompt"
        parts.append(
            f'<rect class="tt-fm-hit" x="{left:.1f}" y="{Y0}" width="{right - left:.1f}" height="{Y1 - Y0}" '
            f'data-x="{px[i]:.1f}" data-label="{label}" data-values="{"|".join(vals)}">'
            f"<title>{label}: {', '.join(spoken)}</title></rect>"
        )
    aria = f"{title} by prompt size, for 1 user and 8 users. The same values are in the full results table below."
    return (
        f'<svg viewBox="0 0 {W} {H}" role="img" tabindex="0" aria-label="{esc(aria)}">' + "".join(parts) + "</svg>"
    )


def speed_fragment(rows):
    out = ['<div class="tt-fm-legend">']
    for i, (users, name) in enumerate(SERIES, 1):
        out.append(f'<span class="tt-fm-key"><span class="tt-fm-swatch tt-fm-s{i}"></span>{name}</span>')
    out.append('<span class="tt-fm-axis-note">Across each chart: prompt size in tokens, log scale</span></div>')
    out.append('<div class="tt-fm-charts">')
    for key, title, sub, unit, log_y in CHARTS:
        out.append(
            '<div class="tt-fm-chart-cell"><figure class="tt-fm-chart" data-series="1 user|8 users">'
            f'<figcaption><span class="tt-fm-chart-title">{esc(title)}</span>'
            f'<span class="tt-fm-chart-unit">{esc(sub)}</span></figcaption>'
            + chart_svg(rows, key, title, unit, log_y)
            + "</figure></div>"
        )
    out.append("</div>")
    return "\n".join(out) + "\n"


def results_fragment(rows):
    head = "".join(f'<th scope="col">{esc(label)}</th>' for key, label in RESULT_COLUMNS)
    body = "".join(
        "<tr>" + "".join(f"<td>{fmt_cell(key, r[key])}</td>" for key, label in RESULT_COLUMNS) + "</tr>" for r in rows
    )
    return (
        '<details class="tt-fm-fold"><summary>Full results table</summary>'
        '<p class="tt-fm-note">Every row is one prompt size at one user count, with a 128-token reply.</p>'
        f'<div class="tt-fm-scroll"><table class="tt-fm-results"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
        "</details>\n"
    )


def tile(label, value, note):
    return (
        f'<div class="tt-fm-stat"><span class="tt-fm-stat-label">{esc(label)}</span>'
        f'<span class="tt-fm-stat-value">{esc(value)}</span><span class="tt-fm-stat-note">{esc(note)}</span></div>'
    )


def peak_note(users, prompt):
    if users == 1:
        return f"tokens per second for 1 user, {prompt:,}-token prompt"
    return f"tokens per second across {users} users, {prompt:,}-token prompts"


def stats_fragment(m, rows):
    peak_out = max(rows, key=lambda r: r["output_tokens_per_s_all_users"])
    peak_in = max(rows, key=lambda r: r["prompt_tokens_per_s"])
    tiles = [
        tile("Max context", f"{m['context']:,}", "tokens per request"),
        tile("Users at once", f"{m['users']:,}", f"each with its own {m['context']:,}-token context"),
        tile(
            "Peak output speed",
            f"{peak_out['output_tokens_per_s_all_users']:,.0f}",
            peak_note(int(peak_out["users"]), int(peak_out["prompt_tokens"])),
        ),
        tile(
            "Peak prompt reading",
            f"{peak_in['prompt_tokens_per_s']:,.0f}",
            peak_note(int(peak_in["users"]), int(peak_in["prompt_tokens"])),
        ),
    ]
    return '<div class="tt-fm-stats">' + "".join(tiles) + "</div>\n"


def bar_row(label, value, error, fill_class):
    text = f"{value:.1f}%" + (f" &plusmn; {error:.1f}" if error is not None else "")
    return (
        f'<div class="tt-fm-bar-row"><span class="tt-fm-bar-label">{esc(label)}</span>'
        f'<div class="tt-fm-bar{fill_class}"><span style="width:{value:.1f}%"></span></div><b>{text}</b></div>'
    )


def pending_row(label, text):
    return (
        f'<div class="tt-fm-bar-row"><span class="tt-fm-bar-label">{esc(label)}</span>'
        f'<span class="tt-fm-pending">{esc(text)}</span></div>'
    )


def accuracy_fragment(m):
    out = [
        '<div class="tt-fm-acc-legend">'
        '<span class="tt-fm-key"><span class="tt-fm-key-box tt-fm-key-tt"></span>Measured on TT-QuietBox 2</span>'
        f'<span class="tt-fm-key"><span class="tt-fm-key-box"></span>Published by {esc(m["vendor"])}</span>'
        '<span class="tt-fm-scale">Bars run from 0 to 100%</span></div>',
        '<table class="tt-fm-acc"><thead class="tt-fm-sr-only"><tr><th scope="col">Benchmark</th><th scope="col">Scores</th></tr></thead><tbody>',
    ]
    for row in m["accuracy"]:
        detail = "; ".join(x for x in (row["about"], row.get("items"), row.get("settings")) if x)
        cell = bar_row("Measured", row["measured"], row.get("error"), " tt-fm-bar-tt")
        term = row.get("published_term", "Published")
        if row.get("published") is None:
            cell += pending_row(term, row["published_label"])
        else:
            cell += bar_row(term, row["published"], row.get("published_error"), "")
        out.append(f'<tr><th scope="row">{esc(row["name"])}<small>{esc(detail)}</small></th><td>{cell}</td></tr>')
    out.append("</tbody></table>")
    return "\n".join(out) + "\n"


def minimax_fragments(m):
    tiles = [
        tile("Time per clip", f"{m['median_s']:.1f} s", f"median wall time of {len(m['runs']) - 1} seeded runs"),
        tile("Clip length", f"{m['clip_s']:.1f} s", f"{m['frames']} frames at {m['fps']} fps, {m['resolution']}, stereo audio"),
        tile("Warm-up clip", f"{m['warm_up_s']:.1f} s", "first request after the server reported ready"),
        tile("First clip after serve start", f"{m['first_clip_s']:,} s", "first boot, including the weight download and kernel build"),
    ]
    stats = '<div class="tt-fm-stats">' + "".join(tiles) + "</div>\n"
    body = "".join(
        f"<tr><td>{esc(r['run'])}</td><td>{r['seed']}</td><td>{r['wall_s']:.1f}</td></tr>" for r in m["runs"]
    )
    runs = (
        '<div class="tt-fm-scroll"><table class="tt-fm-results tt-fm-runs"><thead><tr>'
        '<th scope="col">Run</th><th scope="col">Seed</th><th scope="col">Wall time (s)</th></tr></thead>'
        f"<tbody>{body}</tbody></table></div>\n"
    )
    return stats, runs


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    models = json.loads((DATA / "models.json").read_text(encoding="utf-8"))
    for slug, m in models.items():
        out = ROOT / slug
        if "sweep" in m:
            rows = read_sweep(m["sweep"])
            write(out / "stats.html", stats_fragment(m, rows))
            write(out / "accuracy.html", accuracy_fragment(m))
            write(out / "speed.html", speed_fragment(rows))
            write(out / "results.html", results_fragment(rows))
        else:
            stats, runs = minimax_fragments(m)
            write(out / "stats.html", stats)
            write(out / "runs.html", runs)
        print(slug)


if __name__ == "__main__":
    main()
