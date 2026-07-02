from nrt.pipeline import Pipeline
from nrt.processing.transform import transform_records
from nrt.quality.checks import run_quality_checks


def test_transform_records_adds_processed_flag():
    records = [{"id": 1}]
    result = transform_records(records)
    assert result[0]["processed"] is True


def test_quality_check_passes_for_valid_records():
    records = [{"id": 1}]
    run_quality_checks(records, {"enabled": True, "rules": [{"name": "not_null", "column": "id"}]})


def test_pipeline_run(capsys):
    config = {
        "pipeline": {"name": "test_pipeline"},
        "quality": {"enabled": True, "rules": [{"name": "not_null", "column": "id"}]},
    }
    Pipeline(config).run()
    captured = capsys.readouterr()
    assert "test_pipeline" in captured.out
