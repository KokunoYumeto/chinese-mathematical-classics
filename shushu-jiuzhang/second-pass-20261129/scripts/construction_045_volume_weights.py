"""Check the scope of the Siku height-weighted hauling average.

This is a conditional comparison, not a replacement of the historical text.
It assumes the same straight-sided terrace and constant earth-state ratios
as the volume formula, with the four stated path factors applied by layer.
"""
from fractions import Fraction as F
from pathlib import Path
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parents[1]

def calculate():
    def volume_below(h):
        # Integral of (150 - 5h/6)(170 - 5h/6), in cubic chi.
        return 25500*h - F(400, 3)*h*h + F(25, 108)*h*h*h
    heights = [F(0), F(40), F(60), F(80), F(120)]
    volumes = [volume_below(b)-volume_below(a)
               for a, b in zip(heights, heights[1:])]
    total = sum(volumes)
    height_weights = [(b-a)/120 for a,b in zip(heights,heights[1:])]
    volume_weights = [v/total for v in volumes]
    factors = [F(1), F(5,3), F(7,3), F(5,2)]
    height_mean = sum(w*r for w,r in zip(height_weights,factors))
    volume_mean = sum(w*r for w,r in zip(volume_weights,factors))
    trip = (120 + 40*volume_mean)*F(11,10) + 20
    carrying = total*F(5,3)/F(13,10)*trip/21600
    return {
        'generated_utc': datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z'),
        'source_units': ['shushu-045.5','shushu-045.9','shushu-046.9','shushu-046.10','shushu-046.11'],
        'scope': 'Conditional volume-weighted comparison with the editors\' height-weighted convention; no historical diagram or independent empirical work-rate model is supplied.',
        'assumptions': ['Straight terrace faces, with horizontal breadth and length linear in height.', 'The four stated scaffold factors apply uniformly within the four height intervals.', 'Earth-state conversion and load size are constant across layers; costs add per load.'],
        'heights_chi': [str(x) for x in heights],
        'layer_compacted_volumes_cubic_chi': [str(x) for x in volumes],
        'total_compacted_volume_cubic_chi': str(total),
        'height_weights': [str(x) for x in height_weights],
        'volume_weights': [str(x) for x in volume_weights],
        'scaffold_factors': [str(x) for x in factors],
        'siku_height_weighted_mean': str(height_mean),
        'conditional_volume_weighted_mean': str(volume_mean),
        'conditional_mean_trip_bu': str(trip),
        'conditional_carrying_workdays': str(carrying),
        'conclusion': 'The exact height-weighted ratio 11/6 is not the volume-weighted mean of the tapering terrace under these assumptions. The historical computation is retained and identified as a height-weighted convention.'
    }

if __name__ == '__main__':
    result = calculate()
    (ROOT/'records/construction_045_volume_weights.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
