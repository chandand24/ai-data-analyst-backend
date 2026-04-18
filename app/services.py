import pandas as pd

df_global = None


#  LOAD CSV
def process_csv(file_path):

    global df_global

    df = pd.read_csv(file_path)

    df.columns = [col.strip().lower() for col in df.columns]

    df = df.convert_dtypes()

    df_global = df

    return {
        "rows": len(df),
        "columns": list(df.columns),
        "preview": df.head().to_dict(orient="records")
    }


#  SUM
def column_sum(column):

    global df_global

    if df_global is None:
        return {"error": "No data uploaded"}

    column = column.lower()

    if column not in df_global.columns:
        return {"error": f"Column '{column}' not found"}

    if not pd.api.types.is_numeric_dtype(df_global[column]):
        return {"error": "Column must be numeric"}

    result = df_global[column].sum()

    return {
        "column": column,
        "sum": int(result)
    }


#  MEAN
def column_mean(column):

    global df_global

    if df_global is None:
        return {"error": "No data uploaded"}

    column = column.lower()

    if column not in df_global.columns:
        return {"error": f"Column '{column}' not found"}

    if not pd.api.types.is_numeric_dtype(df_global[column]):
        return {"error": "Column must be numeric"}

    result = df_global[column].mean()

    return {
        "column": column,
        "mean": float(result)
    }


# GROUPBY SUM
def groupby_sum(group_col, value_col):

    global df_global

    if df_global is None:
        return {"error": "No data uploaded"}

    group_col = group_col.lower()
    value_col = value_col.lower()

    if group_col not in df_global.columns:
        return {"error": f"Group column '{group_col}' not found"}

    if value_col not in df_global.columns:
        return {"error": f"Value column '{value_col}' not found"}

    if not pd.api.types.is_numeric_dtype(df_global[value_col]):
        return {"error": "Value column must be numeric"}

    result = (
        df_global.groupby(group_col)[value_col]
        .sum()
        .sort_values(ascending=False)
    )

    return {str(k): int(v) for k, v in result.to_dict().items()}


#  GET ALL COLUMNS
def get_columns():

    global df_global

    if df_global is None:
        return {"error": "No data"}

    return list(df_global.columns)


#  CHART DATA (FINAL STANDARD FUNCTION)
def chart_data(group_col, value_col, chart_type="bar"):

    global df_global

    if df_global is None:
        return {"error": "No data"}

    group_col = group_col.lower()
    value_col = value_col.lower()

    if group_col not in df_global.columns:
        return {"error": f"Column '{group_col}' missing"}

    if value_col not in df_global.columns:
        return {"error": f"Column '{value_col}' missing"}

    if not pd.api.types.is_numeric_dtype(df_global[value_col]):
        return {"error": "Value column must be numeric"}

    result = (
        df_global.groupby(group_col)[value_col]
        .sum()
        .sort_values(ascending=False)
    )

    labels = list(result.index)
    values = [int(v) for v in result.values]

    return {
        "chart": chart_type,
        "labels": labels,
        "values": values
    }


#  NUMERIC COLUMNS
def numeric_columns():

    global df_global

    if df_global is None:
        return []

    numeric = df_global.select_dtypes(include="number")

    return list(numeric.columns)


#  AUTO ANALYSIS (VERY POWERFUL FEATURE)
def auto_analysis():

    global df_global

    if df_global is None:
        return {"error": "No data uploaded"}

    analysis = {}

    analysis["rows"] = len(df_global)
    analysis["columns"] = list(df_global.columns)

    numeric_cols = df_global.select_dtypes(include=['number']).columns

    stats = {}

    for col in numeric_cols:
        stats[col] = {
            "sum": float(df_global[col].sum()),
            "mean": float(df_global[col].mean()),
            "max": float(df_global[col].max()),
            "min": float(df_global[col].min())
        }

    analysis["statistics"] = stats

    return analysis


#  SIMPLE CHART API (used by frontend)
def get_chart_data(group_col, value_col):

    global df_global

    if df_global is None:
        return {"error": "No data"}

    group_col = group_col.lower()
    value_col = value_col.lower()

    if group_col not in df_global.columns or value_col not in df_global.columns:
        return {"error": "Invalid columns"}

    result = df_global.groupby(group_col)[value_col].sum()

    return {
        "labels": [str(x) for x in result.index],
        "values": [int(v) for v in result.values]
    }