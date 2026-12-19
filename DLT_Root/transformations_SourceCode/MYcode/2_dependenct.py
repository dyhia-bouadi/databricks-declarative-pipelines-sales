# import dlt 
# from pyspark.sql.functions import col, year, month, datediff, upper, when, coalesce, lit, sum as _sum, count, avg, round as _round
# from pyspark.sql.window import Window
# from pyspark.sql.functions import row_number

# '''creating an End-To-End basic pipeline'''


# #Staging Area 
# @dlt.table(
#     name="staging_orders",
#     comment="Staging Area for orders"
# )

# def staging_orders():
 
#     df=spark.readStream.table("dltcatalog.source.orders")
#     return df
    


# # Creating transformed area
# @dlt.view(
#     name="transformed_orders",
#     comment="Transformed area for orders"
# )
# def transformed_orders():
#     df = spark.readStream.table("staging_orders")

#     # 1. Add new columns
#     df = (df.withColumn("total_amount", col("quantity") * col("price"))
#              .withColumn("order_year", year("order_date"))
#              .withColumn("order_month", month("order_date"))
#              .withColumn("days_to_ship", datediff("ship_date", "order_date")))

#     # 2. Clean data
#     df = (df.withColumn("order_status", upper(col("order_status")))
#               .withColumn("ship_date", coalesce(col("ship_date"), lit("1900-01-01").cast("date"))))

#     # 3. Add a category with a condition
#     df = df.withColumn(
#         "order_size",
#         when(col("total_amount") >= 500, "large")
#         .when(col("total_amount") >= 100, "medium")
#         .otherwise("small")
#     )

#     # 4. Replace NULL with a default value
#     df = df.fillna({"customer_id": 0, "product": "unknown"})

#     return df


# # Creating aggregated area

# @dlt.table(
#     name="aggregated_orders",
#     comment="Aggregated area for orders"
# )
# def aggregated_orders():
#     df = spark.readStream.table("transformed_orders")
#     df=df.groupBy("order_status").count()
#     return df 
    










