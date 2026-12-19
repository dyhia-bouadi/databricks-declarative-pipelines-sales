import dlt

from pyspark.sql.functions import *
from pyspark.sql.types import *


#transforming Customers data
@dlt.view(
 name="Customers_enr_view",

)
def Customers_stg_trns():
  
    df= spark.readStream.table("Customers_stg")
    df= df.withColumn("customer_name",upper(col("customer_name")))
    return df 

  



# creating destination silver table 

dlt.create_streaming_table (
    name="Customers_enr"
)

dlt.create_auto_cdc_flow(
    target="Customers_enr",
    source="Customers_enr_view",
    keys=["customer_id"],
    sequence_by="last_updated",
    stored_as_scd_type=1

)