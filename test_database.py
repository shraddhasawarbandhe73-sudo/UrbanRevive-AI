from src.database import create_database, save_asset, get_assets


def test_database_operations(tmp_path):

    import src.database as database

    database.DATABASE_NAME = str(tmp_path / "test.db")

    create_database()

    save_asset(
        "Old Government Building",
        "Nagpur",
        "Needs repair",
        "Yes"
    )

    records = get_assets()

    assert len(records) == 1
    assert records[0][1] == "Old Government Building"
    assert records[0][2] == "Nagpur"