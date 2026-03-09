from pyspark.sql.functions import col

def transform_sales_data(df):

    transformed_df = (
        df
        .filter(col("amount") > 0)
        .withColumn("amount_with_tax", col("amount") * 1.18)
    )

    return transformed_df