from drone_toolkit.srt_from_log import ms_to_srt_time, PARSERS

def test_ms_to_srt_time():
    assert ms_to_srt_time(0) == "00:00:00,000"
    assert ms_to_srt_time(61000) == "00:01:01,000"

def test_parsers_registered():
    assert "dji" in PARSERS
    assert "ardupilot" in PARSERS
    assert "px4" in PARSERS
