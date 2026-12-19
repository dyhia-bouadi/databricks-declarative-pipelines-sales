# append flow 
#An append flow in DLT lets several sources write into one streaming table. Each source is its own flow, and each flow keeps adding (appending) its new rows to the same target table.
import dlt 

#sales expectation 
sales_rules={
    "rule_1":"sales_id is not null"
}



#Empty streaming table 
dlt.create_streaming_table(
    name="sales_stg",
    expect_all_or_drop = sales_rules
)


# creating East Sales flow 
@dlt.append_flow(target="sales_stg")
def east_sales():
    df=spark.readStream.table("dltcatalog.source.sales_east")
    return df


# creating West Sales flow 
@dlt.append_flow(target="sales_stg")
def west_sales():
    df=spark.readStream.table("dltcatalog.source.sales_west")
    return df