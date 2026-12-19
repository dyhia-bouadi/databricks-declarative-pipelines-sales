# this is just my note and testing with order source 

# import dlt 

# #create streaming table 

# @dlt.table(
#     name="streaming_table"
# )


# def streaming_table():
  
#     df=spark.readStream.table("dltcatalog.source.orders")
#     return df



# # create materialized view 
# @dlt.table(
#     name="mat_view",
#     comment="materialized view"
# )

# def mat_view():
  
#   df=spark.read.table("dltcatalog.source.orders")
#   return df


# # create batch view

# dlt.view(
#     name="batch_view",
#     comment="batch view"
# )

# def batch_view():
  
#   df=spark.read.table("dltcatalog.source.orders")
#   return df



# #  create streaming view

# dlt.view(
#     name="streaming_view",
#     comment="batch view"
# )

# def batch_view():
  
#   df=spark.readStream.table("dltcatalog.source.orders")
#   return df
