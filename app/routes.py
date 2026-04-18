from fastapi import APIRouter, UploadFile, File
from fastapi.encoders import jsonable_encoder
import os
import app.services as services
# ✅ IMPORT SERVICES
from app.services import (
    process_csv,
    column_sum,
    column_mean,
    groupby_sum,
    get_columns,
    chart_data,
    get_chart_data,
    auto_analysis,
    numeric_columns
    
)

# ✅ IMPORT AI
from app.ai_service import (
    parse_query_dynamic,
    execute_query_dynamic,
    generate_insight
)

router = APIRouter()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# 📁 UPLOAD CSV
@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    data = process_csv(file_path)

    return jsonable_encoder({
        "message": "CSV uploaded successfully",
        "data": data
    })


# 🧪 TEST API
@router.get("/test")
def test_api():
    return {
        "status": "API working",
        "project": "AI Data Analyst Dashboard"
    }


# ❤️ HEALTH CHECK
@router.get("/health")
def health():
    return {"status": "healthy"}


# 📊 GET ALL COLUMNS
@router.get("/columns")
def columns():
    return get_columns()


# 📊 SUM
@router.get("/analyze/sum/{column}")
def sum_column(column: str):
    return column_sum(column)


# 📊 MEAN
@router.get("/analyze/mean/{column}")
def mean_column(column: str):
    return column_mean(column)


# 📊 GROUPBY
@router.get("/analyze/groupby")
def groupby(group_col: str, value_col: str):
    return groupby_sum(group_col, value_col)


# 📊 CHART (MAIN)
@router.get("/chart")
def chart(group_col: str, value_col: str):
    return get_chart_data(group_col, value_col)


# 📊 AUTO ANALYSIS
@router.get("/auto-analysis")
def auto():
    return auto_analysis()


# 🤖 AI QUERY
@router.get("/ai-query")
def ai_query(q: str):

    import app.services as services

    # 🔒 safety check
    if services.df_global is None:
        return {
            "message": "Please upload CSV first",
            "result": {"error": "No data"}
        }

    try:
        columns = list(services.df_global.columns)

        parsed = parse_query_dynamic(q, columns)

        if "error" in parsed:
            return {
                "query": q,
                "error": parsed["error"]
            }

        result = execute_query_dynamic(parsed)

        if "error" in result:
            return {
                "query": q,
                "parsed": parsed,
                "message": "Execution error",
                "details": result
            }

        insight = generate_insight(result)

        return {
            "query": q,
            "parsed": parsed,
            "result": result,
            "insight": insight
        }

    except Exception as e:
        return {
            "query": q,
            "error": str(e)
        }