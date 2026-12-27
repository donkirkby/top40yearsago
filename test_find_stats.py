import pandas as pd
import pytest

from find_stats import display_songs


@pytest.mark.parametrize('positions, week, expected', [
    ([10, 12], 0, 'entered the #Top10 and peaked at 10.'),
    ([10, 8], 0, 'entered the #Top10 at 10. It peaked at 8 on 08 Jan 1983.'),
    ([10, 12, 10], 2, 'entered the #Top10 at 10. It peaked at 10 on 01 Jan 1983.'),
])
def test_entry_and_peak(positions, week, expected, capsys):
    all_weeks = pd.DataFrame([
        dict(song_id=1, song='Example', performer='Test Artist', instance=1,
             chart_position=position, chart_date=f'1983-01-{7 * i + 1:02d}',
             time_on_chart=i + 1)
        for i, position in enumerate(positions)
    ])

    display_songs('entered the #Top10', all_weeks.iloc[[week]], all_weeks, 1)

    message = capsys.readouterr().out.splitlines()[1]
    assert message == (f'40 years ago this week, "Example" by #TestArtist '
                       f'{expected} #1980s #MusicHistory #MusicVideo')
