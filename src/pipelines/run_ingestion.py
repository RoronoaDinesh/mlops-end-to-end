from src.data_ingestion.ingestion import ingest_data

if __name__ == "__main__":
    ingest_data(
        source_url="https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv",
        output_dir="data/raw"
    )
