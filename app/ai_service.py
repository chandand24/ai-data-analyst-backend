import app.services as services

# 🧠 PARSE USER QUERY
def parse_query_dynamic(query, columns):

    query = query.lower()

    # 🔹 detect chart type
    chart_type = None
    if "pie" in query:
        chart_type = "pie"
    elif "line" in query:
        chart_type = "line"
    elif "bar" in query:
        chart_type = "bar"

    # 🔹 detect columns
    
    found_cols = []

    for col in columns:
        if col.lower() in query:
            found_cols.append(col) 

    # 🟢 SUM
    if "total" in query or "sum" in query:
        if len(found_cols) == 1:
            return {
                "operation": "sum",
                "column": found_cols[0]
            }

        if len(found_cols) >= 2:
            return {
                "operation": "groupby",
                "group_col": found_cols[1],
                "value_col": found_cols[0],
                "chart_type": chart_type
            }

    # 🟢 MEAN
    if "average" in query or "mean" in query:
        if len(found_cols) >= 1:
            return {
                "operation": "mean",
                "column": found_cols[0]
            }

    # 🟢 GROUPBY
    if "by" in query or "group" in query:
        if len(found_cols) >= 2:
            return {
                "operation": "groupby",
                "group_col": found_cols[1],
                "value_col": found_cols[0],
                "chart_type": chart_type
            }

    # 🟢 HIGHEST / TOP
    if "highest" in query or "top" in query or "compare" in query:

        if len(found_cols) >= 2:
            numeric_col = None
            group_col = None
            for col in found_cols:
                if col in ["sales", "price", "amount"]:  # numeric guesses
                    numeric_col = col
                else:
                    group_col = col

            # fallback
            if not numeric_col:
                numeric_col = found_cols[0]

            if not group_col:
                group_col = found_cols[-1]

            return {
                "operation": "groupby",
                "group_col": group_col,
                "value_col": numeric_col,
                "chart_type": chart_type
            }

    # 🟢 LOWEST
    if "lowest" in query:
        if len(found_cols) >= 2:
            return {
                "operation": "min",
                "group_col": found_cols[1],
                "value_col": found_cols[0]
            }

    return {"error": "Query not understood"}


# ⚙️ EXECUTE QUERY
def execute_query_dynamic(parsed):

    import app.services as services
    df = services.df_global

    try:

        if parsed["operation"] == "sum":
            return {
                "column": parsed["column"],
                "sum": int(df[parsed["column"]].sum())
            }

        if parsed["operation"] == "mean":
            return {
                "column": parsed["column"],
                "mean": float(df[parsed["column"]].mean())
            }

        if parsed["operation"] == "groupby":
            result = df.groupby(parsed["group_col"])[parsed["value_col"]].sum()

            return {k: int(v) for k, v in result.to_dict().items()}
        if parsed["group_col"] == parsed["value_col"]:
            return {"error": "Invalid grouping"}
        

    except Exception as e:
        return {"error": str(e)}
# 💡 GENERATE INSIGHT
def generate_insight(result):

    # SUM
    if isinstance(result, dict) and "sum" in result:
        return f"The total {result['column']} is {result['sum']}."

    # MEAN
    if isinstance(result, dict) and "mean" in result:
        return f"The average {result['column']} is {result['mean']}."

    # GROUPBY INSIGHT
    if isinstance(result, dict) and len(result) > 0:

        try:
            total = sum(result.values())

            max_key = max(result, key=result.get)
            max_val = result[max_key]

            min_key = min(result, key=result.get)
            min_val = result[min_key]

            percent = (max_val / total) * 100

            return (
                f"{max_key} has the highest value ({max_val}), "
                f"while {min_key} has the lowest ({min_val}). "
                f"{max_key} contributes {percent:.2f}% of total."
            )

        except:
            return "Analysis completed."

    return "No insight available."