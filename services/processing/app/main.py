from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from decimal import Decimal
from .payroll import PayrollInput, calculate
app=FastAPI(title="PeopleCore Processing Service",version="1.0.0",description="Demo payroll and workforce analytics service")
class Workforce(BaseModel):
    employees: list[dict]
    attendance: list[dict]=[]
    leave: list[dict]=[]
@app.get("/health")
def health(): return {"status":"healthy","service":"processing"}
@app.post("/payroll/calculate")
def payroll(payload: PayrollInput):
    try: return calculate(payload)
    except Exception as exc: raise HTTPException(status_code=422,detail="Payroll input could not be processed") from exc
@app.post("/analytics/workforce")
def analytics(payload: Workforce):
    total=len(payload.employees); active=sum(1 for e in payload.employees if e.get("status","Active")=="Active")
    present=sum(1 for a in payload.attendance if a.get("status") in ("Present","Late"))
    leave_count=sum(1 for a in payload.attendance if a.get("status")=="On leave")
    departments={}
    for e in payload.employees: departments[e.get("department","Unassigned")]=departments.get(e.get("department","Unassigned"),0)+1
    return {"headcount":total,"active_headcount":active,"attendance_events":len(payload.attendance),"present_or_late":present,"on_leave":leave_count,"department_distribution":departments,"leave_requests":len(payload.leave),"methodology":"Counts supplied synthetic records; not a statistical forecast."}
