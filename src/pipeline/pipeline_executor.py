from src.ingestion.extract_data import read_source_data
from src.transformation.transform_data import transform_sales_data
from src.config.config import CONFIG

def run_pipeline(spark, environment, source_path):

    config = CONFIG[environment]

    df = read_source_data(spark, source_path)

    transformed_df = transform_sales_data(df)

    (
        transformed_df.write
        .mode("overwrite")
        .parquet(config["output_path"])
    )

    print("Pipeline executed successfully")