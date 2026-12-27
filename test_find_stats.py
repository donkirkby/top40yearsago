import pandas as pd
import pytest

from find_stats import find_diffs


@pytest.mark.parametrize('positions,expected', [
    ([15, 12, 9, 10], 'entered the #Top10 and peaked at 9.'),
    ([15, 12, 9, 7], 'entered the #Top10 at 9. It peaked at 7 on 26 Jan 1985.'),
    ([9, 12, 9, 10], 'entered the #Top10 at 9. It peaked at 9 on 05 Jan 1985.'),
])
def test_peak_wording(positions, expected, capsys):
    all_weeks = pd.DataFrame(dict(
        song='Example', performer='Test Band', song_id=1, instance=1,
        chart_date=['1985-01-05', '1985-01-12', '1985-01-19', '1985-01-26'],
        time_on_chart=[1, 2, 3, 4], chart_position=positions, all_time_peak=0))
    this_week = all_weeks[all_weeks.chart_date == '1985-01-19']
    last_week = all_weeks[all_weeks.chart_date == '1985-01-12']

    find_diffs(10, 1, this_week, last_week, all_weeks)

    assert f'#TestBand {expected} #1980s' in capsys.readouterr().out
