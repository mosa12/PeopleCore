from decimal import Decimal, ROUND_HALF_UP
from pydantic import BaseModel, Field, model_validator
CENT = Decimal("0.01")
def cash(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)
class PayrollInput(BaseModel):
    employee_id: str
    basic: Decimal = Field(ge=0)
    hra: Decimal = Field(default=Decimal("0"), ge=0)
    allowances: Decimal = Field(default=Decimal("0"), ge=0)
    overtime_hours: Decimal = Field(default=Decimal("0"), ge=0, le=200)
    overtime_rate: Decimal = Field(default=Decimal("0"), ge=0)
    unpaid_leave_days: Decimal = Field(default=Decimal("0"), ge=0, le=31)
    working_days: Decimal = Field(default=Decimal("26"), gt=0, le=31)
    pf_rate: Decimal = Field(default=Decimal("0.12"), ge=0, le=1)
    tax: Decimal = Field(default=Decimal("0"), ge=0)
    @model_validator(mode="after")
    def valid_leave(self):
        if self.unpaid_leave_days > self.working_days: raise ValueError("Unpaid leave cannot exceed working days")
        return self
def calculate(data: PayrollInput) -> dict:
    basic=data.basic; overtime=data.overtime_hours*data.overtime_rate
    unpaid=basic/data.working_days*data.unpaid_leave_days
    gross=cash(basic+data.hra+data.allowances+overtime-unpaid)
    pf=cash(basic*data.pf_rate); tax=cash(data.tax)
    deductions=cash(pf+tax); net=cash(gross-deductions)
    return {"employee_id":data.employee_id,"basic":cash(basic),"hra":cash(data.hra),"allowances":cash(data.allowances),"overtime":cash(overtime),"unpaid_leave":cash(unpaid),"gross":gross,"pf":pf,"tax":tax,"deductions":deductions,"net_pay":net,"currency":"INR","status":"DEMO_CALCULATION"}
