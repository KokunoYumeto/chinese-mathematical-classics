"""Exact, conditional recomputation of the terrace problem (045.5–048.6).

This is a certificate for the formulas actually described in the edition.
It does not silently repair the received Chinese, infer absent diagrams, or
claim that the height-weighted carrying model is a unique physical model.
All length inputs below are in cun; areas and volumes use their square/cube.
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from datetime import datetime, timezone
import csv
import json

ROOT = Path(__file__).resolve().parents[1]


def prismoid(ns_lower, ns_upper, ew_lower, ew_upper, height):
    return ((2 * ns_upper + ns_lower) * ew_upper
            + (2 * ns_lower + ns_upper) * ew_lower) * F(height, 6)


def masonry(ns_lower, ns_upper, ew_lower, ew_upper, body_brick_thickness):
    height, width = F(1200), F(60)
    south, north = height * F(2, 5), height * F(3, 4)
    lower_stage, middle_stage, upper_stage = south, north - south, height - north
    earth = prismoid(ns_lower, ns_upper, ew_lower, ew_upper, height)
    nsb, nst = ns_lower + 2 * width, ns_upper + 2 * width
    ewb, ewt = ew_lower + 2 * width, ew_upper + 2 * width
    expanded = prismoid(nsb, nst, ewb, ewt, height + body_brick_thickness)
    body = expanded - earth
    gou = (nsb - nst) / 2
    bottom_rate = gou * south / height
    bottom_gu = nsb - bottom_rate
    middle_bottom = bottom_gu - bottom_rate
    middle_rate = gou * middle_stage / height
    middle_gu = middle_bottom - middle_rate
    upper_bottom = middle_gu - middle_rate
    upper_rate = gou * upper_stage / height
    upper_gu = upper_bottom - upper_rate
    counts = [lower_stage / 6, middle_stage / 6, upper_stage / 6]
    treads = [bottom_gu / counts[0], middle_gu / counts[1], upper_gu / counts[2]]
    # The five doubled vertical faces named in 048.3 and 048.5.
    inclined_double_faces = {
        'east_outer_triangle': (nsb + width) * lower_stage,
        'west_upper_triangle': middle_bottom * middle_stage,
        'west_lower_level': (middle_bottom + nsb) * lower_stage,
        'east_inner_upper_triangle': upper_bottom * upper_stage,
        'east_inner_lower_level': (upper_bottom + nsb) * north,
    }
    south_outer_lower, south_outer_upper = ewb + 3 * width, ewt + 3 * width
    south_at_level = south_outer_lower - (south_outer_lower - south_outer_upper) * south / height
    north_outer_lower, north_outer_upper = ewb + 2 * width, ewt + 2 * width
    north_at_level = north_outer_lower - (north_outer_lower - north_outer_upper) * north / height
    level_double_faces = {
        'south': (south_outer_lower + south_at_level) * south,
        'north': (north_outer_lower + north_at_level) * north,
    }
    paths = (sum(inclined_double_faces.values()) + sum(level_double_faces.values())) * width / 2
    footprint_ns = nsb + 2 * width
    footprint_ew = ewb + 3 * width
    footing_area = footprint_ns * footprint_ew - ns_lower * ew_lower
    stone = footing_area * 35
    joint = body + paths
    brick = joint - stone
    brick_unit = F(12) * 6 * F(5, 2)
    stone_unit = F(50) * 20 * 5
    return {
        'input_ns_lower_cun': ns_lower, 'input_ns_upper_cun': ns_upper,
        'input_ew_lower_cun': ew_lower, 'input_ew_upper_cun': ew_upper,
        'body_brick_thickness_cun': body_brick_thickness,
        'earth_cubic_cun': earth,
        'body_shell_cubic_cun': body,
        'bottom_rate_cun': bottom_rate, 'middle_rate_cun': middle_rate,
        'upper_rate_cun': upper_rate,
        'bottom_gu_cun': bottom_gu, 'middle_bottom_cun': middle_bottom,
        'middle_gu_cun': middle_gu, 'upper_bottom_cun': upper_bottom,
        'upper_gu_cun': upper_gu,
        'step_counts_outer_west_inner': counts,
        'treads_cun_outer_west_inner': treads,
        'inclined_double_faces_square_cun': inclined_double_faces,
        'level_double_faces_square_cun': level_double_faces,
        'paths_cubic_cun': paths,
        'joint_cubic_cun': joint,
        'footprint_ns_cun': footprint_ns, 'footprint_ew_cun': footprint_ew,
        'footing_area_square_cun': footing_area,
        'stone_cubic_cun': stone, 'brick_cubic_cun': brick,
        'stone_unit_cubic_cun': stone_unit, 'brick_unit_cubic_cun': brick_unit,
        'stone_pieces_exact': stone / stone_unit,
        'brick_pieces_exact': brick / brick_unit,
    }


def labour(scaffold_ratio, excavation_operations):
    earth_cubic_chi = F(1540000)
    trip_bu = (F(120) + 40 * scaffold_ratio) * F(11, 10) + 20
    daily_loose_cubic_chi = 60 * 360 * F(13, 10) / trip_bu
    loose_cubic_chi = earth_cubic_chi * F(5, 3)
    excavated_cubic_chi = earth_cubic_chi * F(4, 3)
    ramming_days = earth_cubic_chi / 90
    excavation_days = excavation_operations * excavated_cubic_chi / 200
    carrying_days = loose_cubic_chi / daily_loose_cubic_chi
    total = ramming_days + excavation_days + carrying_days
    shares = [total * F(weight, 24) for weight in (9, 8, 7)]
    return {
        'scaffold_to_level_ratio': scaffold_ratio,
        'excavation_operations_counted': excavation_operations,
        'trip_bu': trip_bu,
        'daily_loose_cubic_chi': daily_loose_cubic_chi,
        'ramming_days': ramming_days,
        'excavation_days': excavation_days,
        'carrying_days': carrying_days,
        'total_days_exact': total,
        'county_days_exact_jia_yi_bing': shares,
        'county_days_ceiling_jia_yi_bing': [ceil(x) for x in shares],
        'assigned_days_sum': sum(ceil(x) for x in shares),
    }


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def main():
    masonry_cases = {
        'siku_received_axes_and_thickness': masonry(F(1700), F(700), F(1500), F(500), F(6)),
        'siku_axes_question_thickness': masonry(F(1700), F(700), F(1500), F(500), F(5, 2)),
        'literal_question_axes_and_thickness': masonry(F(1500), F(500), F(1700), F(700), F(5, 2)),
    }
    labour_cases = {
        'received_average_one_excavation_operation': labour(F(79, 72), 1),
        'siku_average_one_excavation_operation': labour(F(11, 6), 1),
        'siku_average_both_excavation_operations': labour(F(11, 6), 2),
    }
    a, b, c = masonry_cases.values()
    assert a['brick_pieces_exact'] == F(30477520, 9)
    assert a['stone_pieces_exact'] == 6594
    assert a['paths_cubic_cun'] == 299070000
    assert a['joint_cubic_cun'] == 642520400
    assert b['brick_pieces_exact'] == F(90612650, 27)
    assert c['brick_pieces_exact'] == F(89595650, 27)
    assert c['stone_pieces_exact'] == 6510
    assert c['paths_cubic_cun'] == 291870000
    assert c['treads_cun_outer_west_inner'] == [F(71, 4), F(209, 14), F(149, 10)]
    l1, l2, l3 = labour_cases.values()
    assert l1['total_days_exact'] == F(432949825, 9477)
    assert l2['total_days_exact'] == F(153668900, 3159)
    assert l3['total_days_exact'] == F(186101300, 3159)
    assert l1['county_days_ceiling_jia_yi_bing'] == [17132, 15229, 13325]
    assert l2['county_days_ceiling_jia_yi_bing'] == [18242, 16215, 14189]
    assert l3['county_days_ceiling_jia_yi_bing'] == [22092, 19638, 17183]
    for value in masonry_cases.values():
        assert value['earth_cubic_cun'] == 1540000000
        assert value['step_counts_outer_west_inner'] == [80, 70, 50]
        assert value['brick_cubic_cun'] + value['stone_cubic_cun'] == value['joint_cubic_cun']
    for value in labour_cases.values():
        assert sum(value['county_days_exact_jia_yi_bing']) == value['total_days_exact']
    result = {
        'generated_utc': datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z'),
        'scope': 'Exact evaluation of the described terrace formulas; alternative inputs are explicitly labelled, not silently substituted.',
        'source_units': ['shushu-045.5', 'shushu-045.6', 'shushu-045.9', 'shushu-046.8',
                         'shushu-046.13', 'shushu-047.1', 'shushu-048.2', 'shushu-048.3',
                         'shushu-048.4', 'shushu-048.5', 'shushu-048.6'],
        'limitations': [
            'The received averaging uses cumulative heights and an extra division by four; the Siku average weights the four height intervals.',
            'No independent physical model of volume-weighted carrying effort is asserted.',
            'Masonry follows the editors\' described vertical-face decomposition; no absent diagram is reconstructed.',
            'The question explicitly puts mao east–west and guang north–south, while the received path computations reverse them.',
            'The body-height addition uses brick thickness six cun in the working, whereas the question and brick-volume calculation give two and a half cun.',
            'Both mattocking and shovelling have the stated rate two hundred; the original method explicitly combines them by halving the divisor.',
            'Exact fractional piece counts are retained; only county labour uses the explicit separate-ceiling rule.',
        ],
        'masonry': encode(masonry_cases), 'labour': encode(labour_cases),
    }
    out = ROOT / 'records/construction_045_certificate.json'
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    with (ROOT / 'records/construction_045_comparison.tsv').open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['case', 'quantity', 'exact_result', 'unit_or_order'])
        for name, values in masonry_cases.items():
            for key in ('brick_pieces_exact', 'stone_pieces_exact', 'body_shell_cubic_cun',
                        'paths_cubic_cun', 'joint_cubic_cun', 'footprint_ns_cun', 'footprint_ew_cun'):
                writer.writerow([name, key, str(values[key]), 'units stated in quantity name'])
            writer.writerow([name, 'treads_cun_outer_west_inner', '; '.join(map(str, values['treads_cun_outer_west_inner'])), 'cun; outer, west, inner'])
        for name, values in labour_cases.items():
            for key in ('trip_bu', 'daily_loose_cubic_chi', 'ramming_days', 'excavation_days',
                        'carrying_days', 'total_days_exact', 'assigned_days_sum'):
                writer.writerow([name, key, str(values[key]), 'units stated in quantity name'])
            writer.writerow([name, 'county_days_ceiling_jia_yi_bing', '; '.join(map(str, values['county_days_ceiling_jia_yi_bing'])), 'workdays; Jia, Yi, Bing'])
    print(json.dumps({'status': 'PASS', 'masonry_cases': len(masonry_cases),
                      'labour_cases': len(labour_cases),
                      'literal_axes_bricks': str(c['brick_pieces_exact']),
                      'literal_axes_stones': str(c['stone_pieces_exact']),
                      'both_operations_days': str(l3['total_days_exact'])}))


if __name__ == '__main__':
    main()
