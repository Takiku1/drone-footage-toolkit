from drone_toolkit.preprocess import QUALITY_PRESETS

def test_quality_presets():
    assert "high" in QUALITY_PRESETS
    assert QUALITY_PRESETS["high"]["crf"] == "18"
