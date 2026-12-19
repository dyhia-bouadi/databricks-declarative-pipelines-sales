import dlt

# dlt Expectation
# customers Expectation
products_rules={
   "rule_1":"product_id IS NOT NULL",
   "rule_2":"Price > 0", 
}

# ingestion products 

@dlt.table(
    name="products_stg"
)
@dlt.expect_all_or_drop(products_rules)


def products_stg():
  df=spark.readStream.table("dltcatalog.source.products")
  return df
