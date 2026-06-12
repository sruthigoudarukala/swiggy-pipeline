import great_expectations as gx
import pandas as pd
import json

# Load data
df = pd.read_csv("swiggy_customer_data.csv")

# Ephemeral context for validation
context = gx.get_context(mode="ephemeral")
suite = context.suites.add(gx.ExpectationSuite(name="swiggy_suite"))
ds = context.data_sources.add_pandas("swiggy_source")
da = ds.add_dataframe_asset("swiggy_asset")
batch_def = da.add_batch_definition_whole_dataframe("swiggy_batch")

from great_expectations.expectations import (
    ExpectColumnValuesToBeUnique,
    ExpectColumnValuesToNotBeNull,
    ExpectColumnValuesToBeBetween,
    ExpectColumnValuesToBeInSet,
)

suite.add_expectation(ExpectColumnValuesToBeUnique(column="customer_id"))
suite.add_expectation(ExpectColumnValuesToNotBeNull(column="customer_id"))
suite.add_expectation(ExpectColumnValuesToBeBetween(column="age", min_value=18, max_value=60))
suite.add_expectation(ExpectColumnValuesToBeBetween(column="avg_order_value", min_value=100, max_value=1500))
suite.add_expectation(ExpectColumnValuesToBeBetween(column="orders_last_30_days", min_value=0, max_value=20))
suite.add_expectation(ExpectColumnValuesToBeBetween(column="days_since_last_order", min_value=0, max_value=90))
suite.add_expectation(ExpectColumnValuesToBeInSet(column="churn", value_set=[0, 1]))
suite.add_expectation(ExpectColumnValuesToBeInSet(column="coupon_used_last_month", value_set=[0, 1]))
suite.add_expectation(ExpectColumnValuesToBeInSet(column="city", value_set=["Bangalore", "Hyderabad", "Chennai", "Mumbai"]))

# Run validation
batch = batch_def.get_batch(batch_parameters={"dataframe": df})
results = batch.validate(suite)

passed = sum(1 for r in results.results if r.success)
failed = len(results.results) - passed
status = "PASSED" if results.success else "FAILED"

print(f"\nResult: {status}")
print(f"Passed: {passed} / {len(results.results)}")

# Save JSON result
output = {
    "status": status,
    "success": results.success,
    "passed": passed,
    "failed": failed,
    "total": len(results.results),
    "failed_checks": [
        {
            "expectation": r.expectation_config.type,
            "column": r.expectation_config.kwargs.get("column")
        }
        for r in results.results if not r.success
    ]
}
with open("validation_result.json", "w") as f:
    json.dump(output, f, indent=2)
print("Saved → validation_result.json")

# Build GX HTML Data Docs (file context, separate from ephemeral)
file_context = gx.get_context(mode="file")
file_context.build_data_docs()
docs_path = file_context.get_docs_sites_urls()[0]['site_url']
print(f"GX Report → {docs_path}")