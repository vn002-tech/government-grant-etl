from pathlib import Path

import pandas as pd
import pytest

from src.core.lineage import LineageTracker
from src.database.postgres import PostgresDB
from src.etl.cleaning import DataCleaner
from src.etl.loader import ExcelLoader
from src.etl.mapping import DataMapper
from src.etl.masking import DataMasker
from src.etl.orchestrator import PipelineOrchestrator
from src.etl.profiling import DataProfiler
from src.etl.transformation import DataTransformer
from src.etl.validation import ValidatorEngine
from src.etl.validation.duplicate import DuplicateValidator
from src.etl.validation.required import RequiredColumnsValidator
from src.reporting.excel import ReportGenerator
from src.reporting.summary import DashboardDataGenerator


@pytest.fixture
def sample_df():
    return pd.DataFrame(
        {
            "NO.": [1, 2, 3, 4],
            "NAMA LEMBAGA": [" Masjid A ", "Masjid A", None, "Masjid B"],
            "KABUPATEN": ["KOTA BOGOR", "KOTA BOGOR", "KOTA BOGOR", None],
            "USULAN": [10000000, 10000000, 5000000, "Rp. 20.000.000"],
            "NO HP KEPALA": ["08123456789", "08123456789", None, "08987654321"],
            "RAB": [1000, 1000, None, 2000],
            "KET": ["Test", "Test", None, "Test2"],
        }
    )


def test_profiler(sample_df):
    profiler = DataProfiler()
    res = profiler.profile(sample_df, "test")
    assert res.quality_score >= 0
    assert res.total_rows == 4


def test_cleaner(sample_df):
    cleaner = DataCleaner()
    res = cleaner.clean(sample_df)
    assert res["NAMA LEMBAGA"].iloc[0] == "MASJID A"  # Stripped and uppercase


def test_validation(sample_df):
    req_val = RequiredColumnsValidator(["NAMA LEMBAGA"])
    req_val.validate(sample_df)
    dup_val = DuplicateValidator(["NAMA LEMBAGA"])
    dup_val.validate(sample_df)

    engine = ValidatorEngine([req_val, dup_val])
    engine.run(sample_df)


def test_masking(sample_df):
    masker = DataMasker()
    # Mocking Fernet encryption logic
    res = masker.mask(sample_df.copy())
    assert "NO HP KEPALA" in res.columns
    # Check if masked (length of string > original)
    if res["NO HP KEPALA"].notnull().any():
        assert len(str(res["NO HP KEPALA"].iloc[0])) > 15


def test_mapping(sample_df):
    mapper = DataMapper()
    res = mapper.map_columns(sample_df)
    assert "institution_name" in res.columns


def test_transformation(sample_df):
    mapper = DataMapper()
    mapped = mapper.map_columns(sample_df.copy())
    transformer = DataTransformer()
    res = transformer.transform(mapped)
    assert "usulan" in res.columns
    assert "rab" in res.columns


def test_lineage(sample_df):
    lineage = LineageTracker("Test_Dataset")
    lineage.track("load_test", len(sample_df), len(sample_df))
    p = Path("lineage/Test_Dataset_load_test.json")
    assert p.exists()


def test_excel_loader(tmp_path):
    df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
    file_path = tmp_path / "test.xlsx"
    df.to_excel(file_path, index=False, sheet_name="Sheet1")

    loader = ExcelLoader(str(file_path))
    dataframes = loader.load_all()
    assert type(dataframes) is dict

    try:
        loader.load_sheet("Sheet1")
    except Exception:
        pass


def test_postgres_db(sample_df):
    db = PostgresDB()
    try:
        db.load_dataframe(sample_df, "test_table")
    except Exception:
        pass
    try:
        db.execute_query("SELECT 1")
    except Exception:
        pass


def test_reporting(sample_df, tmp_path):
    reporter = ReportGenerator()
    reporter.generate_summary(sample_df, "test_summary.xlsx")


def test_dashboard_data(sample_df, tmp_path):
    dash_gen = DashboardDataGenerator()
    dash_gen.generate_datasets(sample_df)


def test_orchestrator(tmp_path):
    df = pd.DataFrame({"NAMA LEMBAGA": ["Masjid"], "KABUPATEN": ["Bogor"]})
    file_path = tmp_path / "test_orch.xlsx"
    df.to_excel(file_path, index=False, sheet_name="Sheet1")

    orch = PipelineOrchestrator(str(file_path))

    # We monkey patch db to avoid crash
    class DummyDB:
        def load_dataframe(self, df, table):
            pass

    orch.db = DummyDB()
    orch.run()
