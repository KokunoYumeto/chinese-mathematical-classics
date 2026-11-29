"""Exact reconstruction of the city-wall problem, units 050.3--052.2.

The geometry deliberately retains the received equal-circuit, single-face
model. This certificate checks its arithmetic and distinguishes that model
from a physically complete design, which the Siku editors do not supply.
"""
from pathlib import Path
from fractions import Fraction as F
from math import floor, gcd
import csv
import json

ROOT = Path(__file__).resolve().parents[1]


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def main():
    length_zhang = 1510
    length_chi = length_zhang * 10
    main_section = F((30 + 75) * 30, 2)
    outer_section = F((5 + 10) * 10, 2)
    main_volume = main_section * length_chi
    outer_volume = outer_section * length_chi
    excavated = (main_volume + outer_volume) * F(4, 3)
    moat_mean_width = F(300 + 250, 2)
    moat_area = moat_mean_width * length_chi
    moat_depth = excavated / moat_area
    assert (main_volume, outer_volume, excavated, moat_area, moat_depth) == (
        23782500, 1132500, 33220000, 4152500, 8)

    brick_length, brick_width, brick_thickness = F(12), F(6), F(5, 2)
    brick_volume = brick_length * brick_width * brick_thickness
    upright_face = brick_length * brick_thickness
    end_face = brick_width * brick_thickness
    stone_volume = F(50 * 20 * 5)
    face_length = F(100)
    full_face_count = face_length ** 2 * (9 + 7 + 5)
    footing_volume = (3 * 5) * face_length * (9 * brick_width)
    footing_face_count = footing_volume / brick_width
    components = {
        'platform': F(5 * 54 * 100),
        'seat': F(45, 2) * 36 * 100,
        'shoulder': F(25, 2) * 36 * 84,
        'cap': F(15 * 36 * 66),
    }
    gross_battlement = sum(components.values())
    one_window = F(6) * F(15, 2) * 36
    protective = F(30 * 100 * (3 + 2), 2) / end_face
    base_labour = (
        (main_section + outer_section) * 10 / 60 * 4
        + 20 * (F(7, 10) + F(3, 10))
        + 80 * (F(3, 10) + F(2, 10))
        + 200 * (F(2, 10) + F(2, 10))
        + 2000 * (F(7, 1000) + F(9, 1000))
    )
    assert base_labour == 1272

    cases = {}
    for name, footing_subtraction, window_count, slabs in (
        ('original_material_model', F(0), 1, F(10)),
        ('siku_corrected_material_model', footing_face_count, 3,
         footing_volume / stone_volume),
    ):
        body = (full_face_count - footing_subtraction) / upright_face
        battlement = (gross_battlement - window_count * one_window) / brick_volume
        bricks = body + battlement + protective
        lime = bricks + slabs * 10
        stone_labour = slabs * F(2, 10)
        brick_labour = bricks / 700
        lime_labour = lime / 1000
        task_labour = base_labour + stone_labour + brick_labour + lime_labour
        cooks = task_labour / 60
        officers = task_labour / 120
        unrounded = task_labour + cooks + officers
        rounded = floor(unrounded + F(1, 2))
        workdays = rounded * length_zhang
        cases[name] = {
            'body_bricks_per_zhang': body,
            'battlement_bricks_per_zhang': battlement,
            'protective_wall_bricks_per_zhang': protective,
            'slabs_per_zhang': slabs,
            'bricks_per_zhang': bricks,
            'lime_jin_per_zhang': lime,
            'stone_workdays_per_zhang': stone_labour,
            'brick_workdays_per_zhang': brick_labour,
            'lime_workdays_per_zhang': lime_labour,
            'task_workdays_per_zhang': task_labour,
            'cook_workdays_per_zhang': cooks,
            'officer_workdays_per_zhang': officers,
            'total_unrounded_workdays_per_zhang': unrounded,
            'rounded_workdays_per_zhang': rounded,
            'total_slabs': slabs * length_zhang,
            'total_bricks': bricks * length_zhang,
            'total_lime_jin': lime * length_zhang,
            'total_rounded_workdays': workdays,
            'payment_guan_new_notes': F(workdays, 10),
            'rice_dan': F(workdays, 40),
        }

    original = cases['original_material_model']
    revised = cases['siku_corrected_material_model']
    assert (original['total_slabs'], original['total_bricks'],
            original['total_lime_jin']) == (15100, 12833490, 12984490)
    assert (revised['total_slabs'], revised['total_bricks'],
            revised['total_lime_jin']) == (24462, 12126810, 12371430)
    assert original['task_workdays_per_zhang'] == F(9063183, 7000)
    assert revised['task_workdays_per_zhang'] == F(9064341, 7000)
    assert revised['total_unrounded_workdays_per_zhang'] == F(371637981, 280000)
    assert original['rounded_workdays_per_zhang'] == revised['rounded_workdays_per_zhang'] == 1327

    printed_component_sum = base_labour + F(8499, 700) + 8 + F(499, 1000) + 2
    printed_task_total = 1294 + F(1489, 7000)
    inconsistent_numerator = 1294 * 1000 + 1489
    fractions_literal = F(35489, 60000) + F(95489, 100000) + F(1489, 7000)
    fractions_reconstructed = F(35489, 60000) + F(95489, 120000) + F(1489, 7000)
    product_denominator = 60000 * 120000 * 7000
    product_numerator = (
        35489 * 120000 * 7000 + 95489 * 60000 * 7000
        + 1489 * 60000 * 120000
    )
    residual = product_numerator - product_denominator
    reconstructed_display_total = 1294 + 21 + 10 + fractions_reconstructed
    assert printed_component_sum == 1294 + F(4483, 7000)
    assert fractions_literal == 1 + F(398521, 525000)
    assert fractions_reconstructed == 1 + F(503949, 840000)
    assert (product_denominator, residual) == (50400000000000, 30236940000000)
    assert floor(reconstructed_display_total + F(1, 2)) == 1327

    result = {
        'units': 'shushu-050.3 through shushu-052.2',
        'scope': [
            'Equal main-wall, outer-wall and moat lengths retained as stipulated.',
            'Single-face graded brick model retained; full three-face encasement is not reconstructed.',
            'Four earthwork categories use the same received volume and sixty-cubic-chi work rate.',
            'Workdays are rounded per zhang before multiplication by the circumference.',
            'A sloping rectangular window is treated as a shear of a uniform-section passage.',
        ],
        'earth_and_moat': {
            'main_compacted_volume_cubic_chi': main_volume,
            'outer_compacted_volume_cubic_chi': outer_volume,
            'excavated_moat_volume_cubic_chi': excavated,
            'mean_plan_area_square_chi': moat_area,
            'consistent_depth_chi': moat_depth,
            'received_depth_chi': 80,
            'received_mixed_unit_divisor': moat_mean_width * length_zhang,
        },
        'masonry_geometry_per_zhang': {
            'brick_volume_cubic_cun': brick_volume,
            'stone_volume_cubic_cun': stone_volume,
            'full_face_count_square_cun': full_face_count,
            'footing_volume_cubic_cun': footing_volume,
            'footing_equivalent_face_count_square_cun': footing_face_count,
            'battlement_component_volumes_cubic_cun': components,
            'one_window_volume_cubic_cun': one_window,
        },
        'models': cases,
        'received_arithmetic_faults': {
            'literal_component_sum': printed_component_sum,
            'printed_task_total': printed_task_total,
            'inconsistent_mixed_number_numerator': inconsistent_numerator,
            'literal_three_fraction_sum': fractions_literal,
            'reconstructed_three_fraction_sum': fractions_reconstructed,
            'reconstructed_product_denominator': product_denominator,
            'reconstructed_product_numerator': product_numerator,
            'residual_numerator': residual,
            'greatest_common_measure_of_residual': gcd(residual, product_denominator),
            'reconstructed_display_total': reconstructed_display_total,
            'brick_excess_printed': 70668,
            'brick_excess_correct': original['total_bricks'] - revised['total_bricks'],
        },
        'status': 'PASS: exact arithmetic; physical model limitations stated above',
    }
    records = ROOT / 'records'
    records.mkdir(exist_ok=True)
    (records / 'city_wall_050_certificate.json').write_text(
        json.dumps(encode(result), ensure_ascii=False, indent=2) + '\n')
    with (records / 'city_wall_050_comparison.tsv').open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['quantity', 'original_material_model', 'siku_corrected_material_model'])
        for key in original:
            writer.writerow([key, original[key], revised[key]])
    print('PASS: city-wall geometry, two material models, three arithmetic chains, moat unit error.')


if __name__ == '__main__':
    main()
