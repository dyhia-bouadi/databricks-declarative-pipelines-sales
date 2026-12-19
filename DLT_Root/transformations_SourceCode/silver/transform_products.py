import dlt

from pyspark.sql.functions import *
from pyspark.sql.types import *


#transforming products data
@dlt.view(
 name="products_enr_view",

)
def products_stg_trns():
  
    df= spark.readStream.table("products_stg")
    df= df.withColumn("price",col("price").cast(IntegerType()))
    return df 

  



# creating destination silver table 

dlt.create_streaming_table (
    name="products_enr"
)

dlt.create_auto_cdc_flow(
    target="products_enr",
    source="products_enr_view",
    keys=["product_id"],
    sequence_by="last_updated",
    stored_as_scd_type=1

)