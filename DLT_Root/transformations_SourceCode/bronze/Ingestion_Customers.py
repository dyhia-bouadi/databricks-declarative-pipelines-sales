import dlt

# dlt Expectation
# customers Expectation
customers_rules={
   "rule_1":"customer_id IS NOT NULL",
   "rule_2":"customer_name IS NOT NULL", 
}



# ingestion customers 

@dlt.table(
    name="customers_stg"
)
@dlt.expect_all_or_drop(customers_rules)

def customers_stg():
  df=spark.readStream.table("dltcatalog.source.customers")
  return df