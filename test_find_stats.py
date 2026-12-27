import sys

import pandas as pd
import pytest

from find_stats import main


@pytest.mark.parametrize('leaders, duration', [
    ('BABA', '1 week'),
    ('ABBA', '2 weeks'),
    ('ABBB', None),
])
def test_top_spot(leaders, duration, tmp_path, monkeypatch, capsys):
    # The chart is stored newest first. Only the last consecutive run counts.
    rows = [
        dict(chart_date=f'1986-06-{7 * week:02}', chart_position=1,
             song_id=name, song=name, performer=f'Artist {name}',
             instance=1, time_on_chart=week)
        for week, name in enumerate(leaders, 1)
    ]
    pd.DataFrame(rows[::-1]).to_csv(tmp_path / 'hot100.csv', index=False)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, 'argv', ['find_stats.py', '28 Jun 1986'])

    main()

    posts = [line for line in capsys.readouterr().out.splitlines()
             if line.startswith('40 years ago')]
    if duration is None:
        assert posts == []
    else:
        assert posts == [
            '40 years ago this week, "A" by #ArtistA reached the top spot, '
            f'replacing "B" by #ArtistB after {duration}. '
            '#1980s #MusicHistory #MusicVideo']
